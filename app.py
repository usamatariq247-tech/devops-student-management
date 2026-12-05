import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-me")
DATABASE = os.environ.get("DATABASE_PATH", "students.db")

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL
            )
        """)
        conn.commit()

@app.route("/")
def index():
    init_db()
    with get_db_connection() as conn:
        students = conn.execute("SELECT * FROM students ORDER BY id DESC").fetchall()
    return render_template("index.html", students=students)

@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    course = request.form.get("course", "").strip()
    if not all([name, email, course]):
        flash("Please fill in all fields.", "error")
        return redirect(url_for("index"))
    try:
        with get_db_connection() as conn:
            conn.execute(
                "INSERT INTO students (name, email, course) VALUES (?, ?, ?)",
                (name, email, course)
            )
            conn.commit()
        flash(f"Student {name}added successfully.", "success")
    except sqlite3.IntegrityError:
        flash("That email address is already registered.", "error")
    return redirect(url_for("index"))

@app.route("/update/<int:student_id>", methods=["POST"])
def update_student(student_id):
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    course = request.form.get("course", "").strip()
    if not all([name, email, course]):
        flash("Please fill in all fields.", "error")
        return redirect(url_for("index"))
    try:
        with get_db_connection() as conn:
            cursor = conn.execute(
                "UPDATE students SET name=?, email=?, course=? WHERE id=?",
                (name, email, course, student_id)
            )
            conn.commit()
        flash(f"Student {name}updated." if cursor.rowcount else "Student not found.", "success")
    except sqlite3.IntegrityError:
        flash("That email address is already registered.", "error")
    return redirect(url_for("index"))

@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    with get_db_connection() as conn:
        cursor = conn.execute("DELETE FROM students WHERE id=?", (student_id,))
        conn.commit()
    flash("Student deleted." if cursor.rowcount else "Student not found.", "success")
    return redirect(url_for("index"))

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
