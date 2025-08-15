from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)
message = "oû est la clé?"
encrypted = cipher.encrypt(message.encode())
print("Clé:", key)                   
print("Message Chiffreé:", encrypted)
