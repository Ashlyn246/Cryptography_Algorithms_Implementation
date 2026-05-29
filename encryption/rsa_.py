import rsa

PUBLIC_KEY_FILE = "keys/public.pem"
PRIVATE_KEY_FILE = "keys/private.pem"

def generate_rsa_keys():

    public_key, private_key = rsa.newkeys(2048)

    with open(PUBLIC_KEY_FILE, "wb") as file:
        file.write(public_key.save_pkcs1())

    with open(PRIVATE_KEY_FILE, "wb") as file:
        file.write(private_key.save_pkcs1())

    print("RSA Keys Generated Successfully")