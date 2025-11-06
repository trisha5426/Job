from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

def init_db():
    conn = sqlite3.connect('jobs.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS jobs
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  title TEXT, company TEXT, location TEXT)''')
    conn.commit()
    conn.close()

@app.route('/jobs', methods=['GET'])
def get_jobs():
    conn = sqlite3.connect('jobs.db')
    c = conn.cursor()
    c.execute('SELECT * FROM jobs')
    jobs = [{'id': row[0], 'title': row[1],
             'company': row[2], 'location': row[3]} for row in c.fetchall()]
    conn.close()
    return jsonify(jobs)

@app.route('/jobs', methods=['POST'])
def add_job():
    data = request.get_json()
    conn = sqlite3.connect('jobs.db')
    c = conn.cursor()
    c.execute('INSERT INTO jobs (title, company, location) VALUES (?, ?, ?)',
              (data['title'], data['company'], data['location']))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Job added successfully!'})

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
