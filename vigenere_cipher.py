def encrypt(message, key):
    encrypted = ''
    for i in range(len(message)):
        if 'a' <= message[i] <= 'z':
            key = key.lower()
            # find shift using each letter of the key as the new 'a'
            shift = ord(key[i % len(key)]) - ord('a')
            # shift each character using the new key
            encrypted += chr((ord(message[i]) - ord('a') + shift) % 26 + ord('a'))
        elif 'A' <= message[i] <= 'Z':
            key = key.upper()
            shift = ord(key[i % len(key)]) - ord('A')
            encrypted += chr((ord(message[i]) - ord('A') + shift) % 26 + ord('A'))
        else:
            # spaces or non-alphabetical
            encrypted += message[i]
    return encrypted

def decrypt(message, key):
    decrypted = ''
    for i in range(len(message)):
        if message[i].islower():
            key = key.lower()
            shift = ord(key[i % len(key)]) - ord('a')
            decrypted += chr(ord('z') - (ord('z') - ord(message[i]) + shift) % 26) 
        elif message[i].isupper():
            key = key.upper()
            shift = ord(key[i % len(key)]) - ord('A')
            decrypted += chr(ord('Z') - (ord('Z') - ord(message[i]) + shift) % 26)
        else:
            # spaces or non alphabetical
            decrypted += message[i]
    return decrypted


print('1) Encrypt\n2) Decrypt')
option = int(input('Option: '))
message = str(input('Enter a message: '))
key = str(input('Enter Key: '))
if option == 1:
    print(encrypt(message, key))
elif option == 2:
    print(decrypt(message, key))

# explanation - key: leg