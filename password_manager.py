'''from cryptography.fernet import Fernet

key = Fernet.generate_key()

f = Fernet(key)

password = "Hello@123"

encrypted = f.encrypt(password.encode())
print("Encrypted:", encrypted)

decrypted = f.decrypt(encrypted).decode()
print("Decrypted:", decrypted)


from cryptography.fernet import Fernet

key = Fernet.generate_key()
f = Fernet(key)

password = "Hello@123"
print("Original:", password)
print("Type:", type(password))

encoded = password.encode()
print("\nEncoded:", encoded)
print("Type:", type(encoded))

encrypted = f.encrypt(encoded)
print("\nEncrypted:", encrypted)
print("Type:", type(encrypted))

decrypted = f.decrypt(encrypted)
print("\nDecrypted:", decrypted)
print("Type:", type(decrypted))

decoded = decrypted.decode()
print("\nDecoded:", decoded)
print("Type:", type(decoded))

'''
#encode--encrypt--decrypt--decode
from cryptography.fernet import Fernet, InvalidToken 
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from getpass import getpass  
import base64
import os

# 1. Generate or load salt
def load_salt():
    if os.path.exists("salt.key"):#os--operating to code,path--file location
        with open("salt.key", "rb") as f:
            return f.read()
    else:
        salt = os.urandom(16)
        with open("salt.key", "wb") as f:
            f.write(salt)
        return salt#ends function and sends value out of function

# 2. Get master password
m_pwd = getpass("Enter your master password: ")

var = load_salt()#16bytes random salt

# 3. Generate encryption key ---Password-Based Key Derivation Function 2,Key Derivation Function,Hash-based Message Authentication Code
kdf = PBKDF2HMAC(
    algorithm=hashes.SHA256(),
    length=32,
    salt=var,
    iterations=600000
)
#Hashing ante input data ni fixed-length hash value ga convert cheyadam.256bits=32bytes
key = base64.urlsafe_b64encode(
    kdf.derive(m_pwd.encode())#enters PBKDF2HMAC()--generates 32 bytes
)#Fernet ki URL-safe Base64-encoded key kavali

fer = Fernet(key)


# 4. Verify master password
def verify_password():
    if os.path.exists("pass.txt"):
        with open("pass.txt", "r") as f:
            first = f.readline().rstrip()
        if first:
            try:
                user, token = first.split("|", 1)#1 time split
                fer.decrypt(token.encode())
            except (InvalidToken, ValueError):
                return False
    return True

# Check master password before opening menu
if not verify_password():
    print("Incorrect master password or corrupted data!")
    raise SystemExit
print("Password Manager opened successfully!")

# 5. Add passwords
def add():
    name = input("Enter account name: ").strip()
    pwd = getpass("Enter account password: ")
    # Validate input
    if not name or not pwd:
        print("Account name and password cannot be empty!")
        return
    if "|" in name:
        print("Account name cannot contain |")
        return

    # Encrypt password
    encrypted = fer.encrypt(pwd.encode()).decode()
    # Save encrypted password
    with open("pass.txt", "a") as f:
        f.write(name + "|" + encrypted + "\n")
    print("Password saved successfully!")

# 6. View passwords
def view():
    try:
        with open("pass.txt", "r") as f:
            records = f.readlines()#f.readlines()	Remaining lines ni list ga return chestundi
            if not records:
                print("No passwords saved yet.")
            else:
                print("\n--- Saved Passwords ---")
                for line in records:
                    data = line.rstrip()
                    user, password = data.split("|", 1)

                    # Decrypt password
                    decrypted = fer.decrypt(
                        password.encode()
                    ).decode()
                    
                    print("Account:", user)
                    print("Password:", decrypted)
    except FileNotFoundError:
        print("No passwords saved yet.")

    except (InvalidToken, ValueError):
        print("Incorrect master password or corrupted data.")
        
while True:
    mode=input("would u like to add or view or quit (view,add,q)")
    if mode == "q":
        print("Thank you!")
        break
    elif mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid mode!")
