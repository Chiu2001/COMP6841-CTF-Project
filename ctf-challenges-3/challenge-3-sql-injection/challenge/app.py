"""
app.py
------
A deliberately vulnerable login page. The backend builds its SQL query
by directly concatenating user input into the query string, instead of
using parameterised queries. This makes it vulnerable to SQL injection.

DO NOT use this pattern in real applications. See solution/SOLUTION.md
for the correct, safe approach.

Setup:
    python3 init_db.py
    python3 app.py

Then visit http://127.0.0.1:5000/ in a browser.
"""

import os
import sqlite3

from flask import Flask, render_template_string, request

app = Flask(__name__)

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(SCRIPT_DIR, "users.db")

FLAG = "FLAG{SQL_INJECTION_LOGIN_BYPASSED}"

LOGIN_PAGE = """
<!doctype html>
<title>Staff Login</title>
<h2>Staff Portal Login</h2>
<form method="POST">
  Username: <input type="text" name="username"><br><br>
  Password: <input type="password" name="password"><br><br>
  <input type="submit" value="Login">
</form>
{% if error %}<p style="color:red">{{ error }}</p>{% endif %}
"""

WELCOME_PAGE = """
<!doctype html>
<title>Welcome</title>
<h2>Welcome, {{ username }}!</h2>
<p>You have successfully logged in.</p>
<p><strong>{{ flag }}</strong></p>
"""


def get_connection():
    return sqlite3.connect(DB_PATH)


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        # VULNERABLE: user input is directly concatenated into the SQL
        # query string instead of being passed as a parameter.
        query = (
            f"SELECT id, username FROM users "
            f"WHERE username = '{username}' AND password = '{password}'"
        )

        conn = get_connection()
        try:
            cursor = conn.execute(query)
            user = cursor.fetchone()
        except sqlite3.OperationalError as exc:
            return render_template_string(LOGIN_PAGE, error=f"Database error: {exc}")
        finally:
            conn.close()

        if user:
            return render_template_string(WELCOME_PAGE, username=user[1], flag=FLAG)
        else:
            return render_template_string(LOGIN_PAGE, error="Invalid username or password.")

    return render_template_string(LOGIN_PAGE, error=None)


if __name__ == "__main__":
    if not os.path.exists(DB_PATH):
        print("Database not found. Run init_db.py first.")
    app.run(host="127.0.0.1", port=5000, debug=False)
