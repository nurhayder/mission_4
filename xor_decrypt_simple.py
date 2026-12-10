key = int(input("Enter XOR key: "))
hex_text = input("Enter ciphertext (HEX): ")

data = bytes.fromhex(hex_text)
decrypted = bytes([b ^ key for b in data])

print("Decrypted message:", decrypted.decode("utf-8", errors="replace"))
