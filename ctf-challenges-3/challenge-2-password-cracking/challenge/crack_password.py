"""
crack_password.py
------------------
Interactive tool: enter a candidate password, and this script computes
its MD5 hash and checks it against the leaked hash in leaked_hash.txt.

Usage (works from any directory):
    python3 crack_password.py
    Enter candidate password: sunshine1
"""

import hashlib
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HASH_FILE = os.path.join(SCRIPT_DIR, "leaked_hash.txt")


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

    candidate = input("Enter candidate password: ").strip()
    candidate_hash = md5_hash(candidate)

    print(f"\nMD5({candidate}) = {candidate_hash}")

    if candidate_hash == target_hash:
        flag = f"FLAG{{PASSWORD_CRACKED_{candidate.upper()}}}"
        print("\n[+] Match! This is the correct password.")
        print(f"    Flag: {flag}")
        print("    Submit it with check_flag.py")
    else:
        print("\n[-] No match — try a different password.")
