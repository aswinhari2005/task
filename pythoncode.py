import requests
from bs4 import BeautifulSoup
URL = "https://stackoverflow.com/questions/tagged/python"

def scrape_questions():
    
    response = requests.get(URL)
    if response.status_code != 200:
        print("Failed to retrieve the page")
        return

    
    soup = BeautifulSoup(response.text, "html.parser")

    
    questions = soup.select("h3 a")

    print(f"Total questions found: {len(questions)}\n")

    
    for index, question in enumerate(questions, start=1):
        title = question.get_text(strip=True)
        print(f"{index}. {title}")

if __name__ == "__main__":
    scrape_questions()
