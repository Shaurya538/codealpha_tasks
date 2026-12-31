from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

# Vulnerability 1: Hardcoded Secret Key
app.secret_key = "my_secret_key_123"

def get_db():
    conn = sqlite3.connect("users.db")
    return conn

@app.route("/")
def home():
    return """
    <h1>Secure Coding Review Project</h1>
    <h3>Login Page</h3>

    <form action="/login" method="POST">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="Login">
    </form>

    <h3>Search Page</h3>
    <form action="/search">
        <input type="text" name="query">
        <input type="submit" value="Search">
    </form>
    """

# Vulnerability 2: SQL Injection
@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    conn = get_db()
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"

    cursor.execute(query)
    result = cursor.fetchone()

    conn.close()

    if result:
        return "Login Successful!"

    return "Invalid Credentials!"

# Vulnerability 3: Cross-Site Scripting (XSS)
@app.route("/search")
def search():
    query = request.args.get("query", "")

    return render_template_string(
        "<h2>Search Results for: " + query + "</h2>"
    )

if __name__ == "__main__":
    app.run(debug=True)