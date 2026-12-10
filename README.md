# Single-Byte XOR Decryption Tool



## How it works

1. The user enters a decimal XOR key from `0` to `255`.
2. The user enters ciphertext as hexadecimal text.
3. `bytes.fromhex()` converts the hexadecimal text into bytes.
4. Each ciphertext byte is XORed with the same key.
5. The decrypted bytes are displayed as UTF-8 text.

XOR is reversible when the same key is applied again:

`(plaintext XOR key) XOR key = plaintext`




