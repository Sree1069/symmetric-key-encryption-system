import base64

def encrypt(data, key):
    result = ''.join(chr((ord(c) + 3) % 256) for c in data)
    return base64.b64encode(result.encode()).decode()

def decrypt(data, key):
    decoded = base64.b64decode(data).decode()
    result = ''.join(chr((ord(c) - 3) % 256) for c in decoded)
    return result