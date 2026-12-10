# Single-Byte XOR Decryption Tool

A small Python program for decrypting hexadecimal ciphertext that was encrypted
with a single-byte XOR key.

## Requirements

- Python 3
- No third-party Python packages are required.

## How it works

1. The user enters a decimal XOR key from `0` to `255`.
2. The user enters ciphertext as hexadecimal text.
3. `bytes.fromhex()` converts the hexadecimal text into bytes.
4. Each ciphertext byte is XORed with the same key.
5. The decrypted bytes are displayed as UTF-8 text.

XOR is reversible when the same key is applied again:

`(plaintext XOR key) XOR key = plaintext`

## Run the program

Open a terminal in the folder containing `xor_decrypt.py`, then run:

```bash
python3 xor_decrypt.py
```

Enter the key as a decimal number, not hexadecimal. For example, key `42`
is decimal 42 (the same value as hexadecimal `0x2A`).

## Test example 1 — ASTU Mission 04

**Key (decimal):**

```text
42
```

**Ciphertext (HEX):**

```text
4b595e5f6f695152455875444f4f4e59754b75414f5357
```

**Expected decrypted message:**

```text
astuEC{xor_needs_a_key}
```

## Test example 2 — Simple test

The word `hello` encrypted with decimal key `42` produces this ciphertext:

```text
424f464645
```

**Key (decimal):**

```text
42
```

**Expected decrypted message:**

```text
hello
```

## Input notes

- The key must be a decimal integer from `0` to `255`.
- The ciphertext must be valid hexadecimal, with an even number of digits.
- Spaces and line breaks in the hexadecimal input are accepted.

## Files

- `xor_decrypt.py` — the Python decryption program.
- `README.md` — instructions and test examples.
