from flask import Flask, request, render_template_string
from werkzeug.security import check_password_hash
import sqlite3
import os
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")
def get_db():
    return sqlite3.connect("users.db")
@app.route("/")
def home():
    return """
    <h1>Secure Coding Review</h1>
    <form action="/login" method="POST">
        <input name="username" placeholder="Username">
        <input name="password" type="password" placeholder="Password">
        <button type="submit">Login</button>
    </form>
    <form action="/search">
        <input name="query" placeholder="Search">
        <button type="submit">Search</button>
    </form>
    """
# Secure: Parameterized SQL query
@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT username, password FROM users WHERE username = ?",
        (username,)
    )
    user = cursor.fetchone()
    conn.close()
    if user and check_password_hash(user[1], password):
        return "Login Successful!"

    return "Invalid Credentials!"
# Secure: Template autoescaping
@app.route("/search")
def search():
    query = request.args.get("query", "")
    return render_template_string(
        "<h2>Search Results for: {{ query }}</h2>",
        query=query
    )
if __name__ == "__main__":
    app.run(debug=False)