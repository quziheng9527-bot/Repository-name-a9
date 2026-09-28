import json
import base64
from cryptography.fernet import Fernet

def _make_fernet(key_bytes):
    key = base64.urlsafe_b64encode(key_bytes)
    return Fernet(key)

def encrypt_params(params_dict, key_bytes):
    f = _make_fernet(key_bytes)
    raw = json.dumps(params_dict).encode()
    return f.encrypt(raw).decode()

def decrypt_params(encrypted_str, key_bytes):
    f = _make_fernet(key_bytes)
    raw = f.decrypt(encrypted_str.encode())
    return json.loads(raw)
