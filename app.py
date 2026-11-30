import sqlite3
from flask import Flask, jsonify, render_template

app = Flask(__name__)

@app.route("/api/items")
def list_items():
    conn = sqlite3.connect("votes.db")
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT id, name, votes FROM items ORDER BY votes DESC, id ASC"
    ).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

@app.route("/api/items/<int:item_id>/vote", methods=["POST"])
def vote(item_id):
    conn = sqlite3.connect("votes.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.execute(
        "UPDATE items SET votes = votes + 1 WHERE id = ?", (item_id,)
    )
    if cursor.rowcount == 0:
        conn.close()
        return jsonify(error="Item not found"), 404
    conn.commit()
    row = conn.execute(
        "SELECT id, name, votes FROM items WHERE id = ?", (item_id,)
    ).fetchone()
    conn.close()
    return jsonify(dict(row))


@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)