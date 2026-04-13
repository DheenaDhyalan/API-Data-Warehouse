from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

@app.route('/sales')
def sales():
    conn = sqlite3.connect('sales.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM sales")
    data = cur.fetchall()
    conn.close()
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
