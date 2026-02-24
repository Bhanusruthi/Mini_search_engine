import requests
from bs4 import BeautifulSoup
import sqlite3
import math

# create database
conn = sqlite3.connect("search_engine.db")
cursor = conn.cursor()

# create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS pages (
    url TEXT PRIMARY KEY,
    content TEXT
)
""")

# websites to crawl
urls = [
    "https://www.python.org",
    # "https://www.oracle.com/java/",
    "https://isocpp.org",
    "https://www.w3schools.com",
    "https://developer.mozilla.org",
    "https://www.geeksforgeeks.org",
    "https://leetcode.com",
    "https://www.indiabix.com",
    "https://www.javatpoint.com",
    "https://en.wikipedia.org/wiki/Information_technology",
    "https://en.wikipedia.org/wiki/Data_structure",
    "https://www.w3schools.com/html/",
    "https://www.w3schools.com/css/",
    "https://www.w3schools.com/js/",
    "https://www.geeksforgeeks.org/placement-preparation-gfg/",
    "https://www.indiabix.com/aptitude/questions-and-answers/"
]

# crawl and store data
for url in urls:

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept-Language": "en-US,en;q=0.9"
    }

    try:
        response = requests.get(url, headers=headers, verify=False, timeout=15)

        if response.status_code != 200:
            print("Failed:", url)
            continue

        soup = BeautifulSoup(response.text, "html.parser")

        # extract text
        text = soup.get_text(separator=" ")

        # Force add important keywords manually
        if "leetcode" in url.lower():
            text += " leetcode coding problems dsa programming interview"

        if "geeksforgeeks" in url.lower():
            text += " geeksforgeeks dsa placement coding"

        if "indiabix" in url.lower():
            text += " indiabix aptitude placement questions"

        # Always include URL itself
        text += " " + url.lower()

        cursor.execute(
            "INSERT OR IGNORE INTO pages (url, content) VALUES (?, ?)",
            (url, text)
        )

        print("Crawled:", url)

    except Exception as e:
        print("Error crawling:", url)

# save database
conn.commit()

# search from database
query = input("\nEnter search word: ").lower()

cursor.execute("SELECT url, content FROM pages")
rows = cursor.fetchall()

total_docs = len(rows)

scores = []

# count docs containing query
docs_with_word = sum(
    1 for url, content in rows
    if query in content.lower() or query in url.lower()
)

idf = math.log((total_docs + 1) / (docs_with_word + 1))

# calculate TF-IDF
for url, content in rows:

    words = content.lower().split()

    if not words:
        continue

    url_match = 3 if query in url.lower() else 0
    content_match = words.count(query)

    tf = (content_match + url_match) / len(words)

    score = tf * idf

    if score > 0:
        scores.append((url, score))

# sort
scores.sort(key=lambda x: x[1], reverse=True)

print("\nRanked Results:\n")

for url, score in scores:
    print(url, "Score:", round(score, 6))

# close database
conn.close()