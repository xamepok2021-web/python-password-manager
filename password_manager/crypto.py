from cryptography.fernet import Fernet
from key_manager import load_key

key = load_key()
fernet = Fernet(key)

def encrypt_data(data):
    return fernet.encrypt(data.encode())

def decrypt_data(data):
    return fernet.decrypt(data).decode()