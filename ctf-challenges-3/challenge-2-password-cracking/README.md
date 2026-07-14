# Challenge 2 — Password Cracking

**Category:** Password Security
**Difficulty:** ⭐ Beginner
**Status:** 🚧 To do (Day 3)

## Planned Content
- Provide a hash file generated from a weak password (e.g. MD5 / SHA1)
- Players must recover the plaintext password (the flag) using a
  dictionary/wordlist attack
- Explain the risk of unsalted hashes and rainbow table attacks

## Files to Add (following the standard structure)
- `challenge/`: hash file + challenge description
- `solution/generate_challenge.py`: script used to create the challenge
- `solution/solve.py`: solution script (dictionary attack, e.g. via
  Python `hashlib` or `hashcat`)
- `solution/SOLUTION.md`: full walkthrough, security analysis, defence
  mechanisms, and reflection
