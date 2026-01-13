from flask import Flask, request, redirect, render_template_string
import sqlite3

app = Flask(__name__)

# Database initialization
def get_db():
    return sqlite3.connect("users.db")

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Python CRUD</title>
</head>
<body>

<h2>Python CRUD (Single File)</h2>

<form method="POST">
    <input type="hidden" name="id" value="{{ user.id if user else '' }}">
    <input type="text" name="name" placeholder="Name" 
           value="{{ user.name if user else '' }}" required>
    <input type="email" name="email" placeholder="Email" 
           value="{{ user.email if user else '' }}" required>
    <button type="submit">{{ 'Update' if user else 'Save' }}</button>
</form>

<br>

<table border="1" cellpadding="8">
<tr>
    <th>ID</th>
    <th>Name</th>
    <th>Email</th>
    <th>Actions</th>
</tr>

{% for u in users %}
<tr>
    <td>{{ u[0] }}</td>
    <td>{{ u[1] }}</td>
    <td>{{ u[2] }}</td>
    <td>
        <a href="/edit/{{ u[0] }}">Edit</a> |
        <a href="/delete/{{ u[0] }}"
           onclick="return confirm('Delete this record?')">Delete</a>
    </td>
</tr>
{% endfor %}
</table>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    conn = get_db()
    cursor = conn.cursor()

    # CREATE or UPDATE
    if request.method == "POST":
        user_id = request.form.get("id")
        name = request.form["name"]
        email = request.form["email"]

        if user_id:
            cursor.execute(
                "UPDATE users SET name=?, email=? WHERE id=?",
                (name, email, user_id)
            )
        else:
            cursor.execute(
                "INSERT INTO users (name, email) VALUES (?, ?)",
                (name, email)
            )
        conn.commit()
        return redirect("/")

    # READ
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()

    return render_template_string(HTML, users=users, user=None)

@app.route("/edit/<int:id>")
def edit(id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE id=?", (id,))
    user = cursor.fetchone()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()

    return render_template_string(
        HTML,
        users=users,
        user={"id": user[0], "name": user[1], "email": user[2]}
    )

@app.route("/delete/<int:id>")
def delete(id):
    conn = get_db()
    conn.execute("DELETE FROM users WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
