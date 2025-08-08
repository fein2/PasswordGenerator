import random
import string

def generate_password(length):
    """Generate a random password with a mix of characters."""
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password

if __name__ == "__main__":
    try:
        password_length = int(input("Enter the desired password length: "))
        if password_length < 1:
            print("Password length must be at least 1.")
        else:
            new_password = generate_password(password_length)
            print("Your new password is:", new_password)
    except ValueError:
        print("Invalid input. Please enter a number.")