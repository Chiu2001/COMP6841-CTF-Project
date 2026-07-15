# Beginner CTF Challenges — COMP6841 Project

This repository contains 4 beginner-level CTF challenges designed for this
project, covering classical cryptography, password security, SQL injection,
and OSINT. The written project report (background research, design
methodology, and reflections) is submitted separately as a Word/PDF file;
this repository holds the challenge code, materials, and solution
write-ups referenced as evidence in that report.

> ⚠️ **Spoiler Warning:** Each challenge's `solution/` folder contains the
> full answer, including the flag. This repository is organised for
> assessment purposes (to show the complete design and solving process).
> If you want to try solving a challenge yourself, only open its
> `README.md` and `challenge/` folder — do not look inside `solution/`.

## Project Structure

```
ctf-challenges/
├── README.md                          <- this file
├── challenge-1-classical-cipher/      ✅ Completed (Day 2)
│   ├── README.md                      <- challenge description (player-facing)
│   ├── challenge/
│   │   └── ciphertext.txt             <- file given to players
│   └── solution/
│       ├── generate_challenge.py      <- script used to create the challenge
│       ├── solve.py                   <- solution script
│       ├── ciphertext_output.txt
│       └── SOLUTION.md                <- full walkthrough + security analysis + reflection
│
├── challenge-2-password-cracking/     ✅ Completed (Day 3)
│   ├── README.md
│   ├── challenge/
│   │   ├── leaked_hash.txt
│   │   ├── crack_password.py
│   │   └── check_flag.py
│   └── solution/
│       ├── generate_challenge.py
│       ├── solve.py
│       └── SOLUTION.md
│
├── challenge-3-sql-injection/          ✅ Completed (Day 4)
│   ├── README.md
│   ├── challenge/
│   │   ├── app.py
│   │   ├── init_db.py
│   │   ├── requirements.txt
│   │   └── check_flag.py
│   └── solution/
│       ├── solve.py
│       └── SOLUTION.md
│
├── challenge-4-osint/                 🚧 To do (Day 5)
│
└── docs/                              (optional) diagrams, project overview, etc.
```

## Common Structure for Each Challenge

Every challenge folder follows the same structure for consistency:

1. **Challenge Description** — `README.md`, shown to players (description + hints)
2. **Learning Objective** — the core security concept being taught
3. **Challenge Materials** — `challenge/`, the files given to players
4. **Solution Walkthrough** — `solution/SOLUTION.md`, step-by-step solve process
5. **Security Analysis** — why the vulnerability exists and its real-world relevance
6. **Defence Mechanisms** — how to prevent this class of vulnerability
7. **Reflection** — design challenges and lessons learned while creating it

## Challenge Overview

| # | Name | Topic | Difficulty | Status |
|---|------|-------|------------|--------|
| 1 | [Classical Cipher](./challenge-1-classical-cipher) | Cryptography (Vigenère) | ⭐ Beginner | ✅ Done |
| 2 | [Password Cracking](./challenge-2-password-cracking) | Password Security | ⭐ Beginner | ✅ Done |
| 3 | [SQL Injection](./challenge-3-sql-injection) | Web Application Security | ⭐ Beginner | ✅ Done |
| 4 | OSINT | Information Gathering | ⭐ Beginner | 🚧 To do |

## Development Timeline (7-Day Plan)

| Day | Content |
|-----|---------|
| Day 1 | Introduction / Background Research / Challenge Design Template / Report Structure |
| Day 2 | Challenge 1: Classical Cipher |
| Day 3 | Challenge 2: Password Cracking |
| Day 4 | Challenge 3: SQL Injection |
| Day 5 | Challenge 4: OSINT |
| Day 6 | Testing + Evaluation |
| Day 7 | Final Report + Presentation |
