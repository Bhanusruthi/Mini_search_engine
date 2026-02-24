from flask import Flask, render_template, request
import sqlite3
import math

app = Flask(__name__)

def search_database(query):
    conn = sqlite3.connect("search_engine.db")
    cursor = conn.cursor()
    
    cursor.execute("SELECT DISTINCT url, content FROM pages")
    rows = cursor.fetchall()
    
    total_docs = len(rows)
    scores = {}
    
    docs_with_word = sum(1 for url, content in rows if query in content.lower())
    idf = math.log((total_docs + 1) / (docs_with_word + 1))
    
    for url, content in rows:
        words = content.lower().split()
        
        tf = words.count(query) / len(words) if len(words) > 0 else 0
        
        score = tf * idf
        
        if score > 0:
            scores[url] = score
    
    conn.close()
    
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    
    return sorted_scores


@app.route("/", methods=["GET", "POST"])
def home():
    results = []
    
    if request.method == "POST":
        query = request.form["query"].lower()
        results = search_database(query)
    
    return render_template("index.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)