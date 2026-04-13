import sqlite3

data = [
    (1, "ProductA", 100),
    (2, "ProductB", 200)
]

conn = sqlite3.connect('sales.db')
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS sales(id INT, product TEXT, amount INT)")
cur.executemany("INSERT INTO sales VALUES (?,?,?)", data)

conn.commit()
conn.close()
