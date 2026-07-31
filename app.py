from flask import Flask, render_template, request,redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS registrations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            section TEXT,
            event TEXT
        )
    """)
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_name TEXT,
                event_date TEXT,
                venue TEXT
            )
        """)
    cursor.execute("SELECT COUNT(*) FROM events")
    count=cursor.fetchone()[0]

    if count == 0:
        cursor.executemany("""
            INSERT INTO events (event_name, event_date, venue)
            VALUES (?, ?, ?)
        """, [
            ("Python Workshop", "30 July 2026", "Hall A"),
            ("AI Seminar", "2 August 2026", "Auditorium"),
            ("Web Development Bootcamp", "5 August 2026", "Lab 2"),
            ("Cyber Security Workshop", "10 August 2026", "Conference Hall"),
            ("Data Science Seminar", "15 August 2026", "Seminar Hall"),
            ("Flutter Development Bootcamp", "20 August 2026", "Lab 1")
            
        ])

    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        section = request.form["section"]
        event = request.form["event"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("""
        SELECT * FROM registrations
        WHERE email=? AND event=?
        """, (email, event))
        
        existing = cursor.fetchone()
        
        if existing:
            conn.close()
            return render_template(
                "success.html",
                message="You are already registered for this event!"
            )

        cursor.execute("""
            INSERT INTO registrations (name, email, section, event)
            VALUES (?, ?, ?, ?)
        """, (name, email, section, event))

        conn.commit()
        conn.close()

        return render_template(
            "success.html",
            message="Registration Successful!")

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""SELECT event_name, event_date,venue FROM events""")
    events = cursor.fetchall()
    conn.close()

    return render_template("index.html", events=events)

@app.route("/view")
def view():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM registrations")

    registrations = cursor.fetchall()

    conn.close()

    return render_template("view.html", registrations=registrations)

@app.route("/delete/<int:id>")
def delete(id):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM registrations WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/view")


if __name__ == "__main__":
    init_db()
    app.run(debug=True)