from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

QUOTES = [
    "The secret of getting ahead is getting started. — Mark Twain",
    "It always seems impossible until it’s done. — Nelson Mandela",
    "Simplicity is the soul of efficiency. — Austin Freeman",
    "Well begun is half done. — Aristotle",
    "Code is like humor. When you have to explain it, it’s bad. — Cory House",
]

@app.route('/')
def index():
    return render_template('index.html', title='Random Quote Generator')

@app.get('/api/quote')
def api_quote():
    return jsonify({"quote": random.choice(QUOTES)})

if __name__ == '__main__':
    app.run(debug=True)
