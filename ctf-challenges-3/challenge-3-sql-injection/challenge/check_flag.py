"""
check_flag.py
--------------
Run this script and enter the flag you found to check whether it is
correct.

Note: the correct flag is stored here as a SHA-256 hash, not in plain
text, so simply reading this file won't reveal the answer.

Usage:
    python3 check_flag.py
"""

import hashlib

# SHA-256 hash of the correct flag
CORRECT_FLAG_HASH = "78c4e35e10f26eac94ce542d1731fe8be12f255a8559548ce8a8d0876c8787db"


def check_flag(submitted_flag: str) -> bool:
    submitted_hash = hashlib.sha256(submitted_flag.strip().encode()).hexdigest()
    return submitted_hash == CORRECT_FLAG_HASH


if __name__ == "__main__":
    user_input = input("Enter the flag (format: FLAG{...}): ")

    if check_flag(user_input):
        print("[+] Correct! Well done, you bypassed the login.")
    else:
        print("[-] Incorrect. Keep trying - check the hints in README.md.")
