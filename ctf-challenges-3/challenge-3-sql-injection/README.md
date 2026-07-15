# Challenge 3 — SQL Injection

**Category:** Web Application Security
**Difficulty:** ⭐ Beginner
**Points:** 100

## Description

A small internal staff portal has a login page. You don't have valid
credentials — but you've heard the developer was in a hurry and built
the login query by directly concatenating user input into SQL, instead
of using parameterised queries.

Your task: log in as `admin` **without knowing the password**, and
capture the flag shown on the welcome page.

## Setup (run the vulnerable app locally)

```bash
cd challenge
pip install -r requirements.txt
python3 init_db.py      # creates the database with one admin user
python3 app.py           # starts the server on http://127.0.0.1:5000
```

Then open `http://127.0.0.1:5000` in your browser, or send requests to
it directly (e.g. with `curl` or `solve.py`).

## Files Provided

- [`app.py`](./challenge/app.py) — the vulnerable login application
- [`init_db.py`](./challenge/init_db.py) — sets up the database
- [`requirements.txt`](./challenge/requirements.txt) — dependencies
- [`check_flag.py`](./challenge/check_flag.py) — submit your flag to
  check whether it's correct

## Hints

1. Look at how the login query is built. What happens if your input
   contains a single quote `'`?
2. In SQL, `--` starts a comment — anything after it on that line is
   ignored by the database.
3. If you can make the query stop checking the password entirely, you
   don't need to know it at all.
4. Try entering something unusual in the **username** field — you
   don't need to touch the password field's value for it to matter.

## Flag Format

```
FLAG{...}
```

---
*After solving, see [`solution/SOLUTION.md`](./solution/SOLUTION.md) for the
full walkthrough, security analysis, and defence recommendations.*
