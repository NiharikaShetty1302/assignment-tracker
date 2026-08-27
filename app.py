from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_NAME = "assignments.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            title TEXT NOT NULL,
            due_date TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Pending'
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    assignments = conn.execute(
        'SELECT * FROM assignments ORDER BY due_date ASC'
    ).fetchall()
    conn.close()
    return render_template('index.html', assignments=assignments)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        subject = request.form['subject']
        title = request.form['title']
        due_date = request.form['due_date']
        conn = sqlite3.connect(DB_NAME)
        conn.execute(
            'INSERT INTO assignments (subject, title, due_date) VALUES (?, ?, ?)',
            (subject, title, due_date)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/complete/<int:assignment_id>')
def complete(assignment_id):
    conn = sqlite3.connect(DB_NAME)
    conn.execute(
        'UPDATE assignments SET status = "Done" WHERE id = ?',
        (assignment_id,)
    )
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/delete/<int:assignment_id>')
def delete(assignment_id):
    conn = sqlite3.connect(DB_NAME)
    conn.execute('DELETE FROM assignments WHERE id = ?', (assignment_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)