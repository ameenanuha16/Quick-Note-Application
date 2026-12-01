from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from pathlib import Path

app = Flask(__name__)

DATABASE = Path(__file__).with_name("notes.db")


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_db_connection()
    connection.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()


# Create the database table when the app starts
create_table()


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        note_content = request.form.get("note", "").strip()

        if note_content:
            connection = get_db_connection()
            connection.execute(
                "INSERT INTO notes (content) VALUES (?)",
                (note_content,)
            )
            connection.commit()
            connection.close()

        return redirect(url_for("home"))

    connection = get_db_connection()
    notes = connection.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()
    connection.close()

    return render_template("index.html", notes=notes)


@app.route("/delete/<int:note_id>", methods=["POST"])
def delete_note(note_id):
    connection = get_db_connection()
    connection.execute(
        "DELETE FROM notes WHERE id = ?",
        (note_id,)
    )
    connection.commit()
    connection.close()

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=False)
