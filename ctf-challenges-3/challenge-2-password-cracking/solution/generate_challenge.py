"""
generate_challenge.py
----------------------
Generates the leaked password hash for Challenge 2 (Password Security).
For the challenge author's own use only - do NOT put this in the
challenge/ folder given to players.

Usage:
    python3 generate_challenge.py
"""

import hashlib

# The password is deliberately chosen from a list of commonly used weak
# passwords, and hashed WITHOUT a salt - this is the vulnerability
# players are meant to exploit.
PASSWORD = "sunshine1"


def md5_hash(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()


if __name__ == "__main__":
    hash_value = md5_hash(PASSWORD)

    with open("leaked_hash_output.txt", "w") as f:
        f.write("username:alice\n")
        f.write(f"password_hash:{hash_value}\n")

    flag = f"FLAG{{PASSWORD_CRACKED_{PASSWORD.upper()}}}"

    print("Password used:", PASSWORD)
    print("MD5 hash:", hash_value)
    print("Flag:", flag)
