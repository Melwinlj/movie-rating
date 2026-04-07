from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('ratings.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS ratings
                 (id INTEGER PRIMARY KEY, movie TEXT, rating INTEGER)''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect('ratings.db')
    c = conn.cursor()
    c.execute("SELECT movie, AVG(rating) FROM ratings GROUP BY movie")
    data = c.fetchall()
    conn.close()
    return render_template('index.html', data=data)

@app.route('/rate', methods=['POST'])
def rate():
    movie = request.form['movie']
    rating = int(request.form['rating'])

    conn = sqlite3.connect('ratings.db')
    c = conn.cursor()
    c.execute("INSERT INTO ratings (movie, rating) VALUES (?, ?)", (movie, rating))
    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)