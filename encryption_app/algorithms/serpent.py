import base64

def encrypt(data, key):
    result = ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(data))
    return base64.b64encode(result.encode()).decode()

def decrypt(data, key):
    data = base64.b64decode(data).decode()
    result = ''.join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(data))
    return result
