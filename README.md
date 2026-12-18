# DecodeLabs Internship: Security Scripts

Two small Python scripts I wrote during my DecodeLabs internship (June to July 2026) to practise defensive security basics.

## `pwd checker.py`: password strength checker

- Rejects the password straight away if it appears in a list of common passwords
- Scores it on length (more than 8, 12 or more, 16 or more characters)
- Checks for uppercase letters, lowercase letters, digits and special characters
- Prints how many of each character type it found, a score out of 10 and a rating from weak to very strong

To run it, put a common-passwords list (one password per line, for example from the SecLists project) next to the script, point the path in the script at it, and run:

```bash
python "pwd checker.py"
```

## `encrypt.py`: substitution cipher

A classic substitution cipher: it shuffles the alphabet, digits and punctuation into a random key, then swaps each character of the input for its partner in the key.

```bash
python encrypt.py
```

## What I took from it

- Why length and character variety matter, and why a common password fails however complex it looks
- How a simple substitution cipher works, and why it is easy to break with frequency analysis, which is why real systems use vetted algorithms such as AES
