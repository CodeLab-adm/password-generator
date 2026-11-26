# CODELAB | 100 DAYS OF CODE
# PYTHON EDITION
# DAY 01: PASSWORD GENERATOR

import secrets
import string

def generate_password(length=16):
    groups = [
        string.ascii_lowercase,
        string.ascii_uppercase,
        string.digits,
        string.punctuation,
    ]
    characters = "".join(groups)

    password = [secrets.choice(group) for group in groups]
    password += [secrets.choice(characters) for _ in range(length - len(password))]

    secrets.SystemRandom().shuffle(password)
    return "".join(password)

if __name__ == "__main__":
    try:
        length = int(input("Password length (minimum 8): "))
    except ValueError:
        length = 16
        print("Invalid value, using 16 characters.")

    if length < 8:
        length = 8
        print("Length too short, using 8 characters.")

    print(f"Your password: {generate_password(length)}")