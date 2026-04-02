import sqlite3

def save_report(username, report):
    conn = sqlite3.connect("reports.db")
    c = conn.cursor()

    c.execute("""CREATE TABLE IF NOT EXISTS reports
                 (username TEXT, report TEXT)""")

    c.execute("INSERT INTO reports VALUES (?, ?)", (username, report))

    conn.commit()
    conn.close()