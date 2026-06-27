import sqlite3

conn=sqlite3.connect("notes.db")

conn.execute("""
             
CREATE TABLE IF NOT EXISTS notes(
             id INTEGER Primary Key AutoIncrement,
             content text not null
             )

""")

conn.commit()
conn.close()
print("Database and table created successfully.")