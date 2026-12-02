import sqlite3
from pathlib import Path
from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-before-production"
DB = Path(__file__).with_name("notes.db")

def connection():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    return db

def initialize():
    with connection() as db:
        db.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, body TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP)")

@app.get("/")
def index():
    with connection() as db:
        notes = db.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
    return render_template("index.html", notes=notes)

@app.post("/notes")
def add_note():
    body = request.form.get("body", "").strip()
    if not body:
        flash("Write a note before saving it.")
    else:
        with connection() as db:
            db.execute("INSERT INTO notes (body) VALUES (?)", (body,))
        flash("Note saved.")
    return redirect(url_for("index"))

@app.post("/notes/<int:note_id>/delete")
def delete_note(note_id):
    with connection() as db:
        db.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    flash("Note deleted.")
    return redirect(url_for("index"))

if __name__ == "__main__":
    initialize()
    app.run(debug=True)
