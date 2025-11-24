# test_aes.py
from crypto.aes import encrypt_message, decrypt_message

message = "Hello World!"
password = "1234"

# Encrypt
encrypted_data = encrypt_message(message, password)
print("Encrypted Data (hex):", encrypted_data.hex())

# Decrypt
plaintext = decrypt_message("sS\x18]\x92\xdc]\xcb\xb42V\xcdC\xb0\xf2%,\xad\x03pG\x04\x0eM\x95\x1fOw5P(\n\x1f\x89\xf1\xb9\xebDx\x99\xdd\xf9g\xe9\xc9i&\xe0\xbdd\xed\xff\xd5M9:\xb5\xc0e\xeb~;\xbd\xbbPV\xe4\x93\xa6 Y*H", password)
print("Decrypted Text:", plaintext)
