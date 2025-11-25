import bcrypt

def store_password(password):
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), salt)
    print(f"Password stored: {hashed_password.decode('utf-8')}")
    return hashed_password

def authenticate(stored_hash, password_to_check):
    if bcrypt.checkpw(password_to_check.encode('utf-8'), stored_hash):
        return True 
    else:
        return False
    
if __name__ == "__main__":
    password = input("Set your password: ")
    stored_hash = store_password(password)

    login_password = input("Enter your password to log in: ")
    
    if authenticate(stored_hash, login_password):
        print("Authentication successful! Welcome.")
    else:
        print("Authentication failed! Incorrect password.")
