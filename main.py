from encryption.aes import *
from encryption.rsa_ import *
from encryption.sha import *

print("\n====== CRYPTOGRAPHY SYSTEM ======")
print("1. Generate AES Key")
print("2. Encrypt File")
print("3. Decrypt File")
print("4. Generate RSA Keys")
print("5. Generate SHA-256 File Hash")
print("6. Exit")

while True:

    choice = input("\nEnter your choice: ")

    if choice == "1":
        generate_aes_key()

    elif choice == "2":
        encrypt_file()

    elif choice == "3":
        decrypt_file()

    elif choice == "4":
        generate_rsa_keys()

    elif choice == "5":
        generate_file_hash()

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice")