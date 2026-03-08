import json
import os
from crypto import encrypt_data, decrypt_data

FILE = "passwords.dat"

def load_data():
    if not os.path.exists(FILE):
        return {}
    with open(FILE, "rb") as f:
        encrypted = f.read()
    try:
        decrypted = decrypt_data(encrypted)
        return json.loads(decrypted)
    except:
        return {}
    
def save_data(data):
    json_data = json.dumps(data)
    encrypted = encrypt_data(json_data)
    with open(FILE, "wb") as f:
        f.write(encrypted)