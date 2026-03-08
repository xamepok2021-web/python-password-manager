import random
import string

def generate_password(length=12):

    letters = string.ascii_letters
    digits = string.digits
    symbols = "!@#$%^&*"

    characters = letters + digits + symbols

    password = "".join(random.choice(characters) for _ in range(length))
    
    return password