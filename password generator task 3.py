import random
import string

def generate_password(length, complexity):
    if complexity == 1:
        characters = string.ascii_letters  # a-z, A-Z
    elif complexity == 2:
        characters = string.ascii_letters + string.digits  # a-z, A-Z, 0-9
    elif complexity == 3:
        characters = string.ascii_letters + string.digits + string.punctuation
    else:
        return "❌ Invalid complexity level!"

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

print("🔐 Welcome to Password Generator 🔐")
length = int(input("Enter password length: "))
print("Choose complexity level: ")
print("1 - Letters only (a-z, A-Z)")
print("2 - Letters + Digits (a-z, A-Z, 0-9)")
print("3 - Letters + Digits + Symbols")
complexity = int(input("Enter choice (1-3): "))

generated_password = generate_password(length, complexity)
print(f"✅ Your Generated Password: {generated_password}")