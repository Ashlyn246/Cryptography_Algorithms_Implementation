from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import os

KEY_FILE = "keys/aes_key.bin"

def generate_aes_key():
    key = get_random_bytes(16)

    with open(KEY_FILE, "wb") as file:
        file.write(key)

    print("AES Key Generated")


def encrypt_file():

    filename = input("Enter filename inside files folder: ")

    path = "files/" + filename

    if not os.path.exists(path):
        print("File not found")
        return

    with open(KEY_FILE, "rb") as key_file:
        key = key_file.read()

    cipher = AES.new(key, AES.MODE_EAX)

    with open(path, "rb") as file:
        data = file.read()

    ciphertext, tag = cipher.encrypt_and_digest(data)

    encrypted_path = path + ".enc"

    with open(encrypted_path, "wb") as file:
        file.write(cipher.nonce)
        file.write(tag)
        file.write(ciphertext)

    print("File encrypted successfully")


def decrypt_file():

    filename = input("Enter encrypted filename: ")

    path = "files/" + filename

    if not os.path.exists(path):
        print("Encrypted file not found")
        return

    with open(KEY_FILE, "rb") as key_file:
        key = key_file.read()

    with open(path, "rb") as file:
        nonce = file.read(16)
        tag = file.read(16)
        ciphertext = file.read()

    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)

    data = cipher.decrypt_and_verify(ciphertext, tag)

    decrypted_path = path.replace(".enc", "_decrypted.txt")

    with open(decrypted_path, "wb") as file:
        file.write(data)

    print("File decrypted successfully")