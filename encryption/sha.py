import hashlib
import os

def generate_file_hash():

    filename = input("Enter filename inside files folder: ")

    path = "files/" + filename

    if not os.path.exists(path):
        print("File not found")
        return

    sha256 = hashlib.sha256()

    with open(path, "rb") as file:

        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    print("\nSHA-256 Hash:")
    print(sha256.hexdigest())