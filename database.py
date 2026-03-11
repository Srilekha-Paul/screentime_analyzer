import sqlite3

def save_usage(usage_data):

    conn = sqlite3.connect("usage_data.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usage(
        app TEXT,
        time INTEGER
    )
    """)

    for app, time_used in usage_data.items():
        cursor.execute(
            "INSERT INTO usage (app, time) VALUES (?, ?)",
            (app, time_used)
        )

    conn.commit()
    conn.close()

    print("✅ Data saved to database.")