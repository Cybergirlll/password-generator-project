import secrets
import string
import hashlib
from pathlib import Path
from getpass import getpass
USER_DETAILS_FILEPATH = "users.txt"
PUNCTUATIONS = "@#$%&"

DEFAULT_PASSWORD_LENGTH = 12

INVALID_LENGTH_MESSAGE = f'''
Password length must be between 8 and 16. 
Password length must be a number.
Generating password with default length of {DEFAULT_PASSWORD_LENGTH} characters.
'''
def generate_password(length=12):
    characters = string.ascii_letters + string.digits + PUNCTUATIONS
    pwd = ''.join(secrets.choice(characters) for _ in range(length))
    return pwd
def hash_password(pwd):
    """Hash a password using SHA-256 algorithm"""
    pwd_bytes = pwd.encode('utf-8')
    hashed_pwd = hashlib.sha256(pwd_bytes).hexdigest()
    return hashed_pwd
def save_user(username, hashed_pwd):
    """Save user-details to the users detail file"""
    with open(USER_DETAILS_FILEPATH, "a") as f:
        f.write(f"{username} {hashed_pwd}\n")

def validate_input(password_length):
    try:
        password_length = int(password_length)
        if password_length < 8 or password_length > 16:
            raise ValueError("Password length must be between 8 and 16")
        return password_length
    except ValueError:
        print(INVALID_LENGTH_MESSAGE)
        return DEFAULT_PASSWORD_LENGTH

def register():
    username = input("Enter username: ")

    length = input("Enter Auto Generated Password Length (Number 8-16): ")
    length = validate_input(length)
    password = generate_password(length)

    hashed_password = hash_password(password)
    save_user(username, hashed_password)
    print("User created successfully.")
    print("Your password is:", password)

def main():
    while True:
        print("1. Register\n3. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            register()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()