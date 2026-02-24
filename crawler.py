import requests
from bs4 import BeautifulSoup

urls = [
    "https://example.com",
    "https://www.wikipedia.org",
    "https://www.python.org"
]

documents = {}

for url in urls:
    response = requests.get(url, verify=False)
    soup = BeautifulSoup(response.text, "html.parser")
    text = soup.get_text()
    
    documents[url] = text

query = input("Enter search word: ").lower()

print("\nSearch Results:")

found = False

for url, content in documents.items():
    if query in content.lower():
        print(url)
        found = True

if not found:
    print("No results found")