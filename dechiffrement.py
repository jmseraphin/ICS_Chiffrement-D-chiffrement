from cryptography.fernet import Fernet

key = b'78Ng_O3UDEK2K7Aei1uLTzxbNPD0Zzk0gGkfZcp_G04='
encrypted_message = b'gAAAAABoVnUJKcGI0y1pKQzt-6KOBoRfb1tz_-0y9Nz7kxHwjRa0jleQWMzDOpCvXnRH-pZTgVs3RksSLwugjRuGpJihcwx4L1q5INJSUjGejqvd5w52EwM='

cipher = Fernet(key)
try:
    decrypted = cipher.decrypt(encrypted_message).decode()
    print("Message déchiffré:", decrypted)
except Exception as e:
    print("La clé ou le message chiffré est incorrect.")
    print("Description:", str(e))
