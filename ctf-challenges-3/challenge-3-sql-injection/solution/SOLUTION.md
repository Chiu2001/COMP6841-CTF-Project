# Challenge 3 — Solution Write-up: SQL Injection

## 1. Challenge Description
Players are given a simple staff login page backed by a Flask
application and a SQLite database. The login query is built by
directly concatenating user-supplied input into a SQL string. Players
must exploit this to log in as `admin` without knowing the password,
and retrieve the flag shown on the welcome page.

## 2. Learning Objective
- Understand how SQL injection vulnerabilities arise from unsafely
  building queries with string concatenation
- Understand how a single quote and a SQL comment can be used to alter
  a query's logic
- Practice identifying and exploiting an authentication bypass via SQL
  injection

## 3. Challenge Materials
- `challenge/app.py`: the vulnerable Flask login application
- `challenge/init_db.py`: initialises the SQLite database with one
  admin user (a long, random password that is not meant to be guessed)
- `challenge/requirements.txt`: Python dependencies (Flask)
- `solution/solve.py`: automated exploit script using the `requests`
  library

The vulnerable query construction in `app.py`:
```python
query = (
    f"SELECT id, username FROM users "
    f"WHERE username = '{username}' AND password = '{password}'"
)
```

## 4. Solution Walkthrough

### Step 1: Identify the injection point
The login form takes a username and password and inserts them directly
into a SQL string using an f-string, with no escaping or
parameterisation. Any single quote `'` submitted by the player will be
interpreted as SQL syntax rather than literal text.

### Step 2: Break out of the string with a single quote
Submitting `username = admin'` closes the string literal early,
turning the rest of the input into SQL that the database will try to
execute as part of the query, rather than treat as a literal username.

### Step 3: Comment out the rest of the query
SQL treats `--` as the start of a comment (to end of line). By
submitting:
```
username: admin' --
password: anything
```
the resulting query becomes:
```sql
SELECT id, username FROM users WHERE username = 'admin' --' AND password = ''
```
Everything after `--` is ignored, so the query only checks
`username = 'admin'` — the password check never happens.

### Step 4: Send the payload
```bash
$ python3 solve.py
[*] Sending SQL injection payload to http://127.0.0.1:5000/
    username = "admin' --"
    password = 'anything'
[+] Login bypassed! Flag: FLAG{SQL_INJECTION_LOGIN_BYPASSED}
```

**Flag: `FLAG{SQL_INJECTION_LOGIN_BYPASSED}`**

### Alternative payload
The classic `' OR '1'='1' --` payload also works, because it makes the
`WHERE` clause always evaluate to true regardless of which row is being
checked:
```sql
SELECT id, username FROM users WHERE username = '' OR '1'='1' --' AND password = ''
```

## 5. Security Analysis
- **Root cause**: user input is treated as part of the SQL command
  itself, rather than as data. Because the query is built with plain
  string concatenation/f-strings, any SQL metacharacters in the input
  (quotes, comment markers, boolean operators) change the meaning of
  the query.
- **Impact**: in this challenge the impact is an authentication bypass,
  but the same root cause can allow reading, modifying, or deleting
  arbitrary data (or in more advanced cases, executing operating-system
  commands via the database), depending on the database engine and
  application privileges.
- SQL injection is consistently one of the most common and highest-impact
  vulnerability classes in web applications, which is why it has
  remained on the OWASP Top 10 for years.

## 6. Defence Mechanisms
- **Use parameterised queries / prepared statements** instead of string
  concatenation. In this Flask + sqlite3 example, the fix is:
  ```python
  query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
  cursor = conn.execute(query, (username, password))
  ```
  With parameterised queries, user input is always treated as data,
  never as part of the SQL syntax, regardless of what characters it
  contains.
- Apply the principle of least privilege to the database account used
  by the application (it should not have permissions beyond what the
  application needs).
- Use an ORM (e.g. SQLAlchemy) where practical, since most ORMs
  parameterise queries by default.
- Never store or compare plaintext passwords at all — combine
  parameterised queries with proper password hashing (see Challenge 2)
  so that even a successful injection cannot recover usable
  credentials.

## 7. Reflection
Building a genuinely runnable vulnerable application (rather than a
static file) made this challenge feel more realistic than Challenges 1
and 2 — players interact with a live login form the same way they
would with a real (badly built) internal tool. The most important
design decision was making the vulnerability exploitable through the
simplest possible payload, so that a beginner who understands "a
single quote breaks the query" can reason their way to a working
payload, without needing prior experience with SQL injection
cheat sheets. Setting up the automated solve.py script also reinforced
how a single vulnerable line of backend code can be exploited
programmatically, at scale, and without any manual browser interaction
at all.
