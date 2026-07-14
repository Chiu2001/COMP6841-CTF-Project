"""
decrypt_with_key.py
--------------------
Interactive tool: enter a candidate key, and this script decrypts
ciphertext.txt using that key so you can see whether the result looks
like readable English (and, if you guessed correctly, read the flag).

Usage:
    python3 decrypt_with_key.py
    Enter candidate key: cyber
"""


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


if __name__ == "__main__":
    ciphertext = open("ciphertext.txt").read().strip()

    key = input("Enter candidate key: ").strip()
    decrypted = vigenere_decrypt(ciphertext, key)

    print("\nDecrypted output:")
    print(decrypted)

    if "FLAG{" in decrypted.upper():
        print("\n[+] This looks like readable text with a flag in it!")
        print("    Copy the FLAG{...} part and submit it with check_flag.py")
    else:
        print("\n[-] Doesn't look like English text — try a different key.")
