# Challenge 2 — Solution Write-up: Password Cracking

## 1. Challenge Description
Players are given a leaked username and an unsalted MD5 password hash.
They must recover the plaintext password using a dictionary attack and
submit a flag built from the cracked password.

## 2. Learning Objective
- Understand how password hashing works, and why hashing alone (without
  salting) is not sufficient protection
- Understand how dictionary attacks work against weak, commonly reused
  passwords
- Recognise why fast hash functions like plain MD5/SHA1 are unsuitable
  for password storage

## 3. Challenge Materials
- `challenge/leaked_hash.txt`: leaked username + MD5 hash
- `solution/generate_challenge.py`: script used to create the challenge
  (contains the plaintext password, kept only by the challenge author)
- `solution/solve.py`: automated dictionary-attack solution script

Leaked record:
```
username:alice
password_hash:d5c0607301ad5d5c1528962a83992ac8
```

## 4. Solution Walkthrough

### Step 1: Identify the hash type
The hash is 32 hex characters long, which is characteristic of MD5.
MD5 is fast to compute — great for attackers, terrible for password
storage, since it allows billions of guesses per second on modern
hardware.

### Step 2: Recognise the attack surface
Since the hash is unsalted, the same password will always produce the
same MD5 hash. This means an attacker can precompute hashes for common
passwords (or use existing rainbow tables) instead of hashing on the
fly for every account.

### Step 3: Run a dictionary attack
A small wordlist of commonly used weak passwords (a miniature stand-in
for lists like `rockyou.txt`) is hashed with MD5 and compared against
the target hash:

```python
def md5_hash(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()

for candidate in COMMON_PASSWORDS:
    if md5_hash(candidate) == target_hash:
        print("Password found:", candidate)
        break
```

Full script: see `solve.py`.

### Step 4: Run and verify
```
$ python3 solve.py
[*] Target hash: d5c0607301ad5d5c1528962a83992ac8
[+] Password found: sunshine1
[+] Flag: FLAG{PASSWORD_CRACKED_SUNSHINE1}
```

**Flag: `FLAG{PASSWORD_CRACKED_SUNSHINE1}`**

## 5. Security Analysis
- **No salt**: identical passwords across different accounts produce
  identical hashes, and precomputed rainbow tables can crack them
  instantly.
- **Fast hash function**: MD5 (and SHA1/SHA256 used alone) is designed
  for speed, which is exactly the opposite of what password storage
  needs — an attacker with a modern GPU can compute billions of MD5
  hashes per second.
- **Weak password choice**: `sunshine1` appears in nearly every common
  password wordlist, meaning it would be cracked in milliseconds even
  without any information about the target.
- This combination — weak password + unsalted fast hash — mirrors real
  breaches (e.g. the 2012 LinkedIn breach), where unsalted SHA1 hashes
  of weak passwords were cracked en masse within days of the leak.

## 6. Defence Mechanisms
- Use a purpose-built, slow password-hashing algorithm such as
  **bcrypt**, **scrypt**, or **Argon2**, which are deliberately
  computationally expensive to slow down brute-force and dictionary
  attacks.
- Always add a unique, randomly generated **salt** per password before
  hashing, so identical passwords do not produce identical hashes and
  precomputed tables become useless.
- Enforce minimum password complexity/length and check new passwords
  against known-breached password lists (e.g. via the Have I Been
  Pwned API) at registration time.
- Apply rate limiting and account lockout policies to slow down online
  guessing attempts.

## 7. Reflection
Designing this challenge highlighted how much of password security
depends on decisions made long before a user ever picks a password —
the hashing algorithm and salting strategy chosen by the system matter
far more than most individual password choices. Choosing MD5 without a
salt was a deliberate, realistic mistake to replicate, since it mirrors
real breaches rather than an artificially weakened example. It also
reinforced why "the user should just pick a better password" is not a
sufficient answer on its own — even a moderately strong password can be
cracked quickly if the underlying storage mechanism is weak.
