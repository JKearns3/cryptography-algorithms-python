import math

def matrix_multiply(vector, key_matrix):
    # multiply vector (1x2 matrix) by a matrix
    cipher_vector = [0,0]
    for i in range(2):
            for j in range(2):
                cipher_vector[i] += key_matrix[i][j] * vector[j]
                cipher_vector[i] = cipher_vector[i] % 26
    return cipher_vector

def encrypt(message, key_matrix):
    # if odd number of characters add 'X' to end to make it even number
    odd = False
    if len(message) % 2 == 1:
        odd = True
        message += 'X'

    ciphertext = ''

    for i in range(0, len(message), 2):
        vector = [ord(message[i]) - ord('A'), ord(message[i+1]) - ord('A')]
        cipher_vector = matrix_multiply(vector, key_matrix)
        for j in range(2):
            ciphertext += chr(cipher_vector[j] + ord('A'))
    if odd:
         # remove encrypted 'X' at end if needed
         ciphertext = ciphertext[0: -1]
    return ciphertext

def matrix_inverse(matrix):
    # get the inverse of the key matrix - for decryption
    a = matrix[0][0] 
    b = matrix[0][1]
    c = matrix[1][0]
    d = matrix[1][1]
    det = ((a * d) - (b * c)) % 26
    if math.gcd(det, 26) != 1:
        raise ValueError("Matrix is not invertible (determinant is not coprime with 26)")

    adj = [[d, -b % 26], [-c % 26, a]]
    # find det ** -1 (mod(26))
    x = pow(det, -1, 26)
    inverse = [[0,0], [0,0]]
    for i in range(2):
         for j in range(2):
              inverse[i][j] = (adj[i][j] * x) % 26
    return inverse

def decrypt(ciphertext, key_matrix):
    inverse_matrix = matrix_inverse(key_matrix)
    # if odd number of characters add 'X' to end to make it even number
    odd = False
    if len(ciphertext) % 2 == 1:
        odd = True
        ciphertext += 'X'

    plaintext = ''

    for i in range(0, len(ciphertext), 2):
        vector = [ord(ciphertext[i]) - ord('A'), ord(ciphertext[i+1]) - ord('A')]
        result_vector = matrix_multiply(vector, inverse_matrix)
        for j in range(2):
            plaintext += chr(result_vector[j] + ord('A'))
    if odd:
         # remove 'X' at end if needed
         plaintext = plaintext[0: -1]
    return plaintext
    


# MATH - WKFT
# key = [(4, 1), (3,2)]

print('1) Encrypt\n2) Decrypt')
option = int(input('Option: '))
message = str(input('Enter a message: ')).upper()
key = [[0,0], [0,0]]
print('Enter a (2x2) matrix:')
for i in range(2):
    for j in range(2):
        key[i][j] = int(input(f'Enter for index [{i}][{j}]: '))
    

if option == 1:
    print(encrypt(message, key))
elif option == 2:
    print(decrypt(message, key))

