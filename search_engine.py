documents = {
    "page1": "Python is easy to learn",
    "page2": "Python is used for web development",
    "page3": "Java is also used in software development",
    "page4": "Flask is a Python web framework"
}

query = input("Enter search word: ").lower()

results = []

for page, content in documents.items():
    if query in content.lower():
        results.append(page)

print("Search Results:")

if results:
    for r in results:
        print(r)
else:
    print("No results found")