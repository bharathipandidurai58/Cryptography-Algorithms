from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

key = get_random_bytes(16)

cipher = AES.new(key, AES.MODE_EAX)

message = input("Enter Message: ")

ciphertext, tag = cipher.encrypt_and_digest(message.encode())

print("\nEncrypted Message:")
print(base64.b64encode(ciphertext).decode())

cipher2 = AES.new(key, AES.MODE_EAX, nonce=cipher.nonce)

plaintext = cipher2.decrypt(ciphertext)

print("\nDecrypted Message:")
print(plaintext.decode())