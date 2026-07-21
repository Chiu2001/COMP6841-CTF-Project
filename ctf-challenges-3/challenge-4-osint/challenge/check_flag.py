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
CORRECT_FLAG_HASH = "65fe6f94779a2528dca9073ee1f4314ac80ba61978e2352c1d7e7fdb97c12584"


def check_flag(submitted_flag: str) -> bool:
    submitted_hash = hashlib.sha256(submitted_flag.strip().encode()).hexdigest()
    return submitted_hash == CORRECT_FLAG_HASH


if __name__ == "__main__":
    user_input = input("Enter the flag (format: FLAG{...}): ")

    if check_flag(user_input):
        print("[+] Correct! Well done, you found what Alex left behind.")
    else:
        print("[-] Incorrect. Keep digging - check the hints in README.md.")
