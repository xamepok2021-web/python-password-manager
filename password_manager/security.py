from cryptography.fernet import Fernet
import base64
import hashlib

def get_key(master_password):
    return base64.urlsafe_b64encode(hashlib.sha256(master_password.encode()).digest())
fernet = Fernet(get_key("entered_master_password"))
encrypted = fernet.encrypt(b"my_secret_data")
decrypted = fernet.decrypt(encrypted)

def encrypt_data(data_str, master_password):
    key = get_key(master_password)
    f = Fernet(key)
    return f.encrypt(data_str.encode())

def decrypt_data(encrypted_data, master_password):
    key = generate_key(master_password)
    f = Fernet(key)
    return f.decrypt(encrypted_data).decode()