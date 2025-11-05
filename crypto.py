# crypto.py
import os
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes

# Constants
SALT_SIZE = 16
NONCE_SIZE = 12  # Recommended for AES-GCM
KEY_SIZE = 32    # 256 bits
PBKDF2_ITERS = 200_000
HEADER = b'ENCR'  # file identifier

def derive_key(password: str, salt: bytes) -> bytes:
    """Derive a 256-bit key from password using PBKDF2-HMAC-SHA256."""
    return PBKDF2(password, salt, dkLen=KEY_SIZE, count=PBKDF2_ITERS)

def encrypt_file(in_path: str, out_path: str, password: str) -> None:
    """Encrypt file using AES-256-GCM."""
    salt = get_random_bytes(SALT_SIZE)
    key = derive_key(password.encode('utf-8'), salt)
    nonce = get_random_bytes(NONCE_SIZE)
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)

    with open(in_path, 'rb') as f:
        plaintext = f.read()

    ciphertext, tag = cipher.encrypt_and_digest(plaintext)

    with open(out_path, 'wb') as f:
        f.write(HEADER)
        f.write(salt)
        f.write(nonce)
        f.write(tag)
        f.write(ciphertext)

def decrypt_file(in_path: str, out_path: str, password: str) -> None:
    """Decrypt AES-256-GCM encrypted file."""
    with open(in_path, 'rb') as f:
        header = f.read(len(HEADER))
        if header != HEADER:
            raise ValueError("Invalid file header or not an encrypted file.")
        salt = f.read(SALT_SIZE)
        nonce = f.read(NONCE_SIZE)
        tag = f.read(16)
        ciphertext = f.read()

    key = derive_key(password.encode('utf-8'), salt)
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    plaintext = cipher.decrypt_and_verify(ciphertext, tag)

    with open(out_path, 'wb') as f:
        f.write(plaintext)
