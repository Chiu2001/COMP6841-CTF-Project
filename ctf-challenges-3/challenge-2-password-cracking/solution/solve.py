"""
solve.py
--------
Solution script for Challenge 2: cracks the leaked MD5 password hash
using a dictionary attack against a small wordlist of common weak
passwords.

Usage (works from any directory):
    python3 solve.py
"""

import hashlib
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HASH_FILE = os.path.join(SCRIPT_DIR, "..", "challenge", "leaked_hash.txt")

# A small wordlist of common weak passwords (a tiny stand-in for lists
# like rockyou.txt, which real attackers use and contain millions of
# entries).
COMMON_PASSWORDS = [
    "123456", "password", "123456789", "12345678", "qwerty",
    "letmein", "welcome", "admin", "iloveyou", "monkey",
    "dragon", "sunshine1", "football", "princess", "shadow",
    "master", "trustno1", "abc123", "password1", "hello123",
]


def md5_hash(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()


def load_target_hash() -> str:
    with open(HASH_FILE) as f:
        for line in f:
            if line.startswith("password_hash:"):
                return line.strip().split(":", 1)[1]
    raise ValueError("password_hash line not found in leaked_hash.txt")


if __name__ == "__main__":
    target_hash = load_target_hash()
    print(f"[*] Target hash: {target_hash}")

    for candidate in COMMON_PASSWORDS:
        if md5_hash(candidate) == target_hash:
            flag = f"FLAG{{PASSWORD_CRACKED_{candidate.upper()}}}"
            print(f"[+] Password found: {candidate}")
            print(f"[+] Flag: {flag}")
            break
    else:
        print("[-] Password not found in wordlist. Try a bigger wordlist.")
