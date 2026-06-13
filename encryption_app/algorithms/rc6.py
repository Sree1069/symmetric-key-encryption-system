import base64

def encrypt(data, key):
    result = ""
    for i in range(len(data)):
        result += chr((ord(data[i]) + ord(key[i % len(key)])) % 256)
    return base64.b64encode(result.encode()).decode()

def decrypt(data, key):
    data = base64.b64decode(data).decode()
    result = ""
    for i in range(len(data)):
        result += chr((ord(data[i]) - ord(key[i % len(key)])) % 256)
    return result
