import secrets
import string

def generate_password(length):
    # Character pool: letters, digits, punctuation
    characters = string.ascii_letters + string.digits + string.punctuation
    # Securely generate password
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

if __name__ == "__main__":
    try:
        length = int(input("Enter desired password length: "))
        if length < 4:
            print("Password length must be at least 4.")
        else:
            print("Generated Password:", generate_password(length))
    except ValueError:
        print("Please enter a valid number.")
