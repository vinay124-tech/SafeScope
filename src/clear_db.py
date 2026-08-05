import sqlite3

conn = sqlite3.connect("safescope.db")

conn.execute("DELETE FROM moderation_logs")
conn.commit()

conn.execute("DELETE FROM sqlite_sequence WHERE name='moderation_logs'")
conn.commit()

conn.close()

print("Database cleared successfully.")