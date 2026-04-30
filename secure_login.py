import hashlib
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
db_username = "user1"
db_password_hash = hash_password("mypassword123")

attempts = 0
max_attempts = 3

while attempts < max_attempts:
    username = input("Enter username:")
    password = input("Enter password:")

    if username == db_username and hash_password(password) == db_password_hash:
        print("Login successful")
        break
    else:
        attempts += 1
        print("Login failed")
if attempts == max_attempts:
    print("Too many attempts. Account temporarily locked.")
