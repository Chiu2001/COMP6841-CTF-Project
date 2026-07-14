# Challenge 1 — Classical Cipher (Vigenère)

**Category:** Cryptography
**Difficulty:** ⭐ Beginner
**Points:** 100

## Description

In the early days of information security, people relied on manual
encryption schemes to protect messages. One of the most famous is the
Vigenère cipher — a method that applies multiple Caesar shifts based on
a keyword, once considered unbreakable ("le chiffre indéchiffrable") for
centuries.

You have intercepted a message encrypted with the Vigenère cipher.
Intelligence suggests the challenge author, for the sake of convenience,
used a **common English word related to cybersecurity** as the key.

Your task: recover the key, decrypt the message, and capture the flag.

## Files Provided

- [`ciphertext.txt`](./challenge/ciphertext.txt) — the encrypted message
- [`decrypt_with_key.py`](./challenge/decrypt_with_key.py) — enter a
  candidate key and see the decrypted result
- [`check_flag.py`](./challenge/check_flag.py) — submit your flag to
  check whether it's correct

## Hints

1. Vigenère keys are usually memorable words, not random strings.
2. Try preparing a small wordlist of common English / cybersecurity terms
   and use each one as a candidate key with `decrypt_with_key.py`
   (this is a **dictionary attack**). If the decrypted output looks like
   readable English, you've found the right key.
3. The flag format is `FLAG{...}`.
4. Once you have a flag, confirm it with `check_flag.py`.

## Flag Format

```
FLAG{...}
```

---
*After solving, see [`solution/SOLUTION.md`](./solution/SOLUTION.md) for the
full walkthrough, security analysis, and defence recommendations.*
