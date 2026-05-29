# Cryptography Algorithms Implementation

## Overview
This project is an implementation of a cryptography system in Python, showcasing the capabilities of current cryptography systems in securely encrypting data files and providing hashes for data integrity purposes.

## Features
- AES file encryption and decryption
- RSA public/private key generation
- SHA-256 file hashing
- Menu-driven command line interface
- File handling and secure key storage

## Technologies Used
- Python
- PyCryptodome
- RSA Library

## Project Structure

```text
Cryptography_Algorithms_Implementation/
│
├── encryption/
│   ├── aes.py
│   ├── rsa_.py
│   └── sha.py
│
├── files/
│   └── sample.txt
│
├── keys/
│
├── main.py
├── README.md
└── requirements.txt
```

## Installation

Install the libraries that are needed:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

## Algorithms Implemented

### AES
For secure symmetric file encryption and decryption.

### RSA
Used to create public & private cryptographic keys.

### SHA-256
Used for creating integrity hashes of files.

## Future Improvements
- Hybrid encryption implementation
- Digital signatures
- OpenSSL integration
- GUI interface