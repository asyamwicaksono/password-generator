import string
import secrets

characters = string.ascii_letters + string.digits + string.punctuation
length = int(input("Enter password length: "))
password = ''.join(secrets.choice(characters) for _ in range(length))
print("Generated password:", password)
