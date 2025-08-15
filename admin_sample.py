# admin_sample.py
import os
import sys

# Hardcoded password (bad practice - SonarQube will flag this)
ADMIN_PASSWORD = "admin123"

def authenticate(username, password):
    if username == "admin" and password == ADMIN_PASSWORD:
        print("Authentication successful!")
        return True
    else:
        print("Authentication failed.")
        return False

def list_users():
    # Fake data
    users = ["alice", "bob", "charlie"]
    for i in range(len(users)):  # SonarQube might suggest 'enumerate'
        print(f"User {i+1}: {users[i]}")

def delete_user(username):
    print(f"Deleting user: {username}")
    # Dangerous: command injection risk
    os.system(f"echo 'Deleting {username}'")  

def main():
    if len(sys.argv) < 3:
        print("Usage: python admin_sample.py <username> <password>")
        sys.exit(1)

    username = sys.argv[1]
    password = sys.argv[2]

    if authenticate(username, password):
        list_users()
        delete_user("bob")  # Test deletion

if __name__ == "__main__":
    main()
