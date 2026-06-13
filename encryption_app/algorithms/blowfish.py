from Crypto.Cipher import Blowfish
import base64

def pad(text):
    while len(text) % 8 != 0:
        text += ' '
    return text

def encrypt(data, key):
    key = key.encode()
    cipher = Blowfish.new(key, Blowfish.MODE_ECB)
    encrypted = cipher.encrypt(pad(data).encode())
    return base64.b64encode(encrypted).decode()

def decrypt(data, key):
    key = key.encode()
    cipher = Blowfish.new(key, Blowfish.MODE_ECB)
    decrypted = cipher.decrypt(base64.b64decode(data))
    return decrypted.decode().strip()
