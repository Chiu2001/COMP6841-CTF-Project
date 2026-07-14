# Challenge 1 — Solution Write-up: Classical Cipher (Vigenère)

## 1. Challenge Description
Players are given a message encrypted with the Vigenère cipher and must
recover the key using a dictionary attack, without knowing it in advance,
in order to decrypt the message and obtain the flag.

## 2. Learning Objective
- Understand how the Vigenère cipher (a polyalphabetic substitution cipher) works
- Understand why using a meaningful English word as a key is insecure
- Practice writing a simple dictionary attack script

## 3. Challenge Materials
- `challenge/ciphertext.txt`: the encrypted ciphertext
- `solution/generate_challenge.py`: the script used to create the challenge
  (contains the key `cyber`, kept only by the challenge author)
- `solution/solve.py`: the solution script

Ciphertext:
```
YCMGFOC US KJC GMIUR DLRNJFRXG MG XYKQ DXW. EJBWJKABP TKNIIIU UFVV WQFH WQP
DIEVSSMVU ZFJFTC NSUGPO GIANUSXTYQLP. VFFC RTC WYCPCSESNC US WTCRYVPAZ
EECJZWZU YOH BPMXR GNYJRKGVU EKVYDOJ. HJBK{MKEFRVTC_DMGJCS_GICALIU}
```

## 4. Solution Walkthrough

### Step 1: Identify the cipher
The letter distribution in the ciphertext is uneven, and no single fixed
Caesar shift produces readable text, suggesting a polyalphabetic
substitution cipher — the most common beginner example being the
Vigenère cipher.

### Step 2: Analyse the weakness
The security of the Vigenère cipher depends entirely on the
unpredictability of the key. If the key were truly random and as long as
the plaintext (a one-time pad), it would be theoretically unbreakable.
But if the key is a memorable English word — a common convention among
challenge authors — the key space shrinks dramatically, making a
dictionary attack practical.

### Step 3: Write a dictionary attack script
Prepare a small wordlist of common security-related terms
(`security`, `cyber`, `password`, `admin`, etc.), try each one as the
key, and check whether the decrypted output looks like readable English
(e.g. contains the word `THE`):

```python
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
```

Full script: see `solve.py`.

### Step 4: Run and verify
```
$ python3 solve.py
[+] Found likely key: cyber
[+] Decrypted text:
WELCOME TO THE FIRST CHALLENGE OF THIS CTF. CLASSICAL CIPHERS WERE USED FOR
CENTURIES BEFORE MODERN CRYPTOGRAPHY. THEY ARE VULNERABLE TO FREQUENCY
ANALYSIS AND KNOWN PLAINTEXT ATTACKS. FLAG{VIGENERE_CIPHER_CRACKED}
```

**Flag: `FLAG{VIGENERE_CIPHER_CRACKED}`**

## 5. Security Analysis
- The Vigenère cipher is a **polyalphabetic substitution cipher**, which is
  harder to break with simple frequency analysis than a monoalphabetic
  cipher (e.g. Caesar). However, if the key repeats and is much shorter
  than the plaintext, classical techniques such as Kasiski examination or
  the Index of Coincidence can be used to estimate the key length, after
  which each key-position subsequence can be attacked with frequency
  analysis.
- This challenge deliberately uses a "meaningful English word" as the
  key to demonstrate a real design mistake: **sacrificing key randomness
  for memorability**. This maps directly onto the modern cryptographic
  principle that keys must be high-entropy and randomly generated.

## 6. Defence Mechanisms
- Classical ciphers (Caesar / Vigenère) should never be used to protect
  sensitive data in real systems — they are for educational purposes
  only and do not meet modern security requirements.
- Sensitive data should be encrypted using a well-vetted, modern
  symmetric algorithm (e.g. AES-256-GCM) with a randomly generated,
  high-entropy key, managed through a proper key management system
  (KMS) rather than a memorable word.
- Key rotation and minimum key length/entropy policies are also
  important measures against dictionary attacks.

## 7. Reflection
The hardest part of designing this challenge was calibrating how much
structure to expose in the ciphertext. If the ciphertext showed no
pattern at all, beginners would have no way in; if too many clues were
given (e.g. stating the key is `cyber` outright), the challenge would
lose its point. The final approach — hinting that "the key is a common
security-related word" — let students work out the dictionary-attack
approach themselves. This helped me understand that, as a challenge
author, the goal is to balance **solvability** against **challenge**,
which is a very different mindset from simply solving challenges as a
player.
