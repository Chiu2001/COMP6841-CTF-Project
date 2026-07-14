"""
solve.py
--------
Solution script for Challenge 1: cracks the Vigenère cipher using a
dictionary attack.

Idea:
Challenge authors rarely use a fully random key - they usually pick a
memorable word. So an attacker can prepare a wordlist of common terms
(especially security-related ones), try each one as the key, and check
whether decryption produces readable English text containing "FLAG{".

Usage:
    python3 solve.py
"""

CIPHERTEXT = open("../challenge/ciphertext.txt").read().strip()

# Common wordlist / security-related terms, simulating what a player
# would try as candidate keys
CANDIDATE_KEYS = [
    "security", "hacker", "cyber", "password", "admin",
    "letmein", "secret", "flag", "ctf", "attack",
    "crypto", "vigenere", "cipher", "unsw", "comp6841",
]


def vigenere_decrypt(ciphertext: str, key: str) -> str:
    result = []
    key = key.upper()
    key_index = 0
    for char in ciphertext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            base = ord('A') if char.isupper() else ord('a')
            decrypted_char = chr((ord(char) - base - shift) % 26 + base)
            result.append(decrypted_char)
            key_index += 1
        else:
            result.append(char)
    return ''.join(result)


def looks_like_plaintext(text: str) -> bool:
    # Simple heuristic: does the decrypted text contain the common word
    # "THE"? A more rigorous approach would use letter-frequency analysis.
    return " THE " in f" {text.upper()} "


if __name__ == "__main__":
    for key in CANDIDATE_KEYS:
        candidate = vigenere_decrypt(CIPHERTEXT, key)
        if looks_like_plaintext(candidate):
            print(f"[+] Found likely key: {key}")
            print(f"[+] Decrypted text:\n{candidate}\n")
