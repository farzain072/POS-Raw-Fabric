import rsa
import json
import base64
import os
import hashlib
from pathlib import Path

def generate_keypair():
    """Generates RSA keypair and saves them to files."""
    print("Generating RSA 2048-bit keypair...")
    (pubkey, privkey) = rsa.newkeys(2048)
    
    with open("private.pem", "wb") as f:
        f.write(privkey.save_pkcs1())
    
    with open("public.pem", "wb") as f:
        f.write(pubkey.save_pkcs1())
        
    print("Keys saved to private.pem and public.pem.")
    print("-" * 30)
    print("UPDATING security.py:")
    print("Please copy the content of public.pem into the PUBLIC_KEY_PEM variable in security.py")

def encrypt_data(data_str, key_str):
    """Simple XOR-based masking using HWID as key to make file unreadable."""
    key = hashlib.sha256(key_str.encode()).digest()
    data = data_str.encode()
    masked = bytes([data[i] ^ key[i % len(key)] for i in range(len(data))])
    return base64.b64encode(masked).decode()

def create_license(hwid, client_name, expiry_date):
    """
    Creates an RSA-signed and machine-encrypted license file.
    """
    if not os.path.exists("private.pem"):
        print("Error: private.pem not found. Generate keys first.")
        return

    with open("private.pem", "rb") as f:
        privkey = rsa.PrivateKey.load_pkcs1(f.read())

    # 1. Build Payload
    payload = f"{hwid}|{expiry_date}|{client_name}"
    
    # 2. RSA Sign the Payload
    signature = rsa.sign(payload.encode(), privkey, 'SHA-256')
    sig_b64 = base64.b64encode(signature).decode()

    # 3. Create JSON License Data
    lic_json = json.dumps({
        "client_name": client_name,
        "hwid": hwid,
        "expiry_date": expiry_date,
        "signature": sig_b64
    })

    # 4. Encrypt/Mask the whole thing using the target HWID
    final_blob = encrypt_data(lic_json, hwid)

    output_path = "license.lic"
    with open(output_path, "w") as f:
        f.write(final_blob)
        
    print(f"Success! Non-readable license generated for {client_name}.")
    print(f"Path: {output_path}")
    print(f"HWID Locked: {hwid}")
    print("-" * 30)
    print("This file is now encrypted for the target machine and cannot be read via text editor.")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Secure License Generator Tool")
    parser.add_argument("--gen-keys", action="store_true", help="Generate a new RSA keypair")
    parser.add_argument("--hwid", help="Target Machine Hardware ID")
    parser.add_argument("--name", help="Client/Company Name")
    parser.add_argument("--expiry", help="Expiry Date (YYYY-MM-DD)", default="2030-12-31")

    args = parser.parse_args()

    if args.gen_keys:
        generate_keypair()
    elif args.hwid and args.name:
        create_license(args.hwid, args.name, args.expiry)
    else:
        parser.print_help()
