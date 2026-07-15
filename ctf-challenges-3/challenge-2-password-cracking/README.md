# Challenge 2 — Password Cracking

**Category:** Password Security
**Difficulty:** ⭐ Beginner
**Points:** 100

## Description

A user database was recently leaked in a data breach. The database
administrator stored passwords as plain MD5 hashes — with no salt,
no iteration count, nothing to slow an attacker down.

You've obtained one leaked record:

```
username:alice
password_hash:d5c0607301ad5d5c1528962a83992ac8
```

Your task: recover Alice's plaintext password and capture the flag.

## Files Provided

- [`leaked_hash.txt`](./challenge/leaked_hash.txt) — the leaked username + MD5 hash
- [`crack_password.py`](./challenge/crack_password.py) — enter a candidate
  password and check whether its MD5 hash matches the leaked hash
- [`check_flag.py`](./challenge/check_flag.py) — submit your flag to
  check whether it's correct

## Hints

1. This hash is MD5 — a fast, unsalted hash. That means the same
   password always produces the same hash, with no extra randomness
   to defend against precomputed attacks.
2. Real-world attackers don't guess randomly — they run a **dictionary
   attack**: try every password in a list of commonly used weak
   passwords (e.g. `123456`, `password`, `qwerty`...) and compare each
   hash against the target.
3. Try common weak passwords with `crack_password.py`, one at a time.
4. Once you find the correct password, the flag format is:
   `FLAG{PASSWORD_CRACKED_<PASSWORD>}` (uppercase).

## Flag Format

```
FLAG{PASSWORD_CRACKED_...}
```

---
*After solving, see [`solution/SOLUTION.md`](./solution/SOLUTION.md) for the
full walkthrough, security analysis, and defence recommendations.*
