from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Connect to database
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create table if not exists
def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'Pending',
            created_at TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# Home Page - Show Tasks
@app.route('/')
def index():
    conn = get_db_connection()
    tasks = conn.execute('SELECT * FROM tasks').fetchall()
    conn.close()
    return render_template('index.html', tasks=tasks)

# Add Task
@app.route('/add', methods=['POST'])
def add_task():
    title = request.form['title']
    description = request.form['description']
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = get_db_connection()
    conn.execute(
        'INSERT INTO tasks (title, description, created_at) VALUES (?, ?, ?)',
        (title, description, created_at)
    )
    conn.commit()
    conn.close()
    return redirect('/')

# Delete Task
@app.route('/delete/<int:id>')
def delete_task(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM tasks WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

# Mark as Completed
@app.route('/complete/<int:id>')
def complete_task(id):
    conn = get_db_connection()
    conn.execute(
        "UPDATE tasks SET status = 'Completed' WHERE id = ?",
        (id,)
    )
    conn.commit()
    conn.close()
    return redirect('/')

# Edit Task Page
@app.route('/edit/<int:id>')
def edit(id):
    conn = get_db_connection()
    task = conn.execute('SELECT * FROM tasks WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('edit.html', task=task)

# Update Task
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    title = request.form['title']
    description = request.form['description']

    conn = get_db_connection()
    conn.execute(
        'UPDATE tasks SET title = ?, description = ? WHERE id = ?',
        (title, description, id)
    )
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)