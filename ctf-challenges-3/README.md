# Beginner CTF Challenges — COMP6841 Project

Repository: **https://github.com/Chiu2001/COMP6841-CTF-Project**

This repository contains 4 beginner-level CTF challenges designed for this
project, covering classical cryptography, password security, SQL injection,
and OSINT. The written project report (background research, design
methodology, implementation, testing, and reflections) is submitted
separately as `Report-z5693842.pdf`; this repository holds the challenge
code, materials, and solution write-ups referenced as evidence in that
report.

> ⚠️ **Spoiler Warning:** Each challenge's `solution/` folder contains the
> full answer, including the flag. This repository is organised for
> assessment purposes (to show the complete design and solving process).
> If you want to try solving a challenge yourself, only open its
> `README.md` and `challenge/` folder — do not look inside `solution/`.

## Project Status: All 4 Challenges Complete ✅

| # | Name | Topic | Status |
|---|------|-------|--------|
| 1 | [Classical Cipher](./challenge-1-classical-cipher) | Cryptography (Vigenère) | ✅ Done |
| 2 | [Password Cracking](./challenge-2-password-cracking) | Password Security | ✅ Done |
| 3 | [SQL Injection](./challenge-3-sql-injection) | Web Application Security | ✅ Done |
| 4 | [OSINT](./challenge-4-osint) | Information Gathering | ✅ Done |

Every challenge has been functionally tested end-to-end by the author
(generation → solution path → flag verification), as documented in the
report's Testing and Validation section. Formal black-box testing with an
independent solver is noted there as a planned next step.

## Project Structure

```
ctf-challenges/
├── README.md                              <- this file
│
├── challenge-1-classical-cipher/          ✅ Vigenère cipher
│   ├── README.md                          <- challenge description (player-facing)
│   ├── challenge/
│   │   ├── ciphertext.txt                 <- the encrypted message
│   │   ├── decrypt_with_key.py            <- try a candidate key, see decrypted output
│   │   └── check_flag.py                  <- verify a submitted flag
│   └── solution/
│       ├── generate_challenge.py          <- script used to create the challenge
│       ├── solve.py                       <- automated dictionary-attack solution
│       ├── ciphertext_output.txt
│       └── SOLUTION.md                    <- full walkthrough + security analysis + reflection
│
├── challenge-2-password-cracking/         ✅ Unsalted MD5 password hash
│   ├── README.md
│   ├── challenge/
│   │   ├── leaked_hash.txt                <- leaked username + MD5 hash
│   │   ├── crack_password.py              <- try a candidate password against the hash
│   │   └── check_flag.py
│   └── solution/
│       ├── generate_challenge.py
│       ├── solve.py                       <- automated dictionary attack
│       ├── online_hash_lookup.png         <- evidence: public hash-lookup site also works
│       └── SOLUTION.md
│
├── challenge-3-sql-injection/              ✅ Live vulnerable Flask login app
│   ├── README.md
│   ├── challenge/
│   │   ├── app.py                         <- vulnerable login application (run this)
│   │   ├── init_db.py                     <- sets up the database (run first)
│   │   ├── requirements.txt
│   │   └── check_flag.py
│   └── solution/
│       ├── solve.py                       <- automated exploit via requests
│       └── SOLUTION.md
│
├── challenge-4-osint/                      ✅ Hidden EXIF metadata
│   ├── README.md
│   ├── challenge/
│   │   ├── social_bio.txt                 <- the investigation scenario
│   │   ├── office_photo.jpg               <- the photo containing hidden metadata
│   │   ├── read_metadata.py               <- reads every EXIF field in the photo
│   │   ├── requirements.txt
│   │   └── check_flag.py
│   └── solution/
│       ├── generate_challenge.py
│       ├── solve.py
│       └── SOLUTION.md
│
└── docs/                                   (optional) diagrams, project overview, etc.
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

## Quick Start (running a challenge yourself)

Challenges 1, 2, and 4 are static — just `cd` into the `challenge/` folder
and run the Python scripts directly. Challenge 3 requires starting a local
server first:

```bash
cd challenge-3-sql-injection/challenge
pip install -r requirements.txt
python3 init_db.py
python3 app.py
# then visit http://127.0.0.1:5000
```

Some challenges need extra packages (`piexif`, `Pillow` for Challenge 4;
`flask` for Challenge 3) — each has its own `requirements.txt`.

## Development Timeline (7-Day Plan)

| Day | Content | Status |
|-----|---------|--------|
| Day 1 | Introduction / Background Research / Challenge Design Template / Report Structure | ✅ |
| Day 2 | Challenge 1: Classical Cipher | ✅ |
| Day 3 | Challenge 2: Password Cracking | ✅ |
| Day 4 | Challenge 3: SQL Injection | ✅ |
| Day 5 | Challenge 4: OSINT | ✅ |
| Day 6 | Testing + Evaluation | ✅ |
| Day 7 | Final Report + Presentation | ✅ |

## Other Deliverables

- **Project Report:** `Report-z5693842.pdf` (submitted via Turnitin on Moodle)
- **Presentation:** in-class 5-minute presentation, slides available on request
