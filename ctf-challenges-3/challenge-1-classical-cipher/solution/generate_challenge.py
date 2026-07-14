"""
generate_challenge.py
----------------------
Generates the encrypted file for Challenge 1 (Classical Cryptography -
Vigenère Cipher). This script is for the challenge author's own use only -
do NOT put it in the challenge/ folder given to players, or the key logic
will be revealed.

Usage:
    python3 generate_challenge.py
"""

def vigenere_encrypt(plaintext: str, key: str) -> str:
    result = []
    key = key.upper()
    key_index = 0
    for char in plaintext:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            base = ord('A') if char.isupper() else ord('a')
            encrypted_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(encrypted_char)
            key_index += 1
        else:
            result.append(char)
    return ''.join(result)


if __name__ == "__main__":
    # The key is deliberately a common security-related word, so players
    # can recover it with a dictionary attack.
    KEY = "cyber"

    # Note: braces { } and underscores _ are not letters, so
    # vigenere_encrypt() leaves them unchanged - the outline of FLAG{...}
    # stays visible in the ciphertext. This is intentional: it gives
    # players a structural clue without giving away the key itself.
    plaintext = (
        "WELCOME TO THE FIRST CHALLENGE OF THIS CTF. "
        "CLASSICAL CIPHERS WERE USED FOR CENTURIES BEFORE MODERN CRYPTOGRAPHY. "
        "THEY ARE VULNERABLE TO FREQUENCY ANALYSIS AND KNOWN PLAINTEXT ATTACKS. "
        "FLAG{VIGENERE_CIPHER_CRACKED}"
    )

    ciphertext = vigenere_encrypt(plaintext, KEY)

    with open("ciphertext_output.txt", "w") as f:
        f.write(ciphertext)

    print("Key used:", KEY)
    print("Ciphertext:\n", ciphertext)
