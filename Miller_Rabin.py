import random

def test(n):
    if n <= 3:  # Handle small cases 
        if n == 1:
            return 'composite'  # 1 is not a prime
        return 'inconclusive'  # 2 and 3 are prime
    
    # find integers k, q, with k>0, q odd, so that (n-1 = (2^k)* q)
    q = n-1
    k = 0
    while q % 2 == 0:
        # keep dividing by 2 to get q
        q //= 2
        k += 1
    
    a = random.randint(2, n-2)
    
    # if a^q mod n = 1 then return 'inconclusive'
    if pow(a,q,n) == 1:
        return 'inconclusive'
    
    for j in range(0, k):
        # if a^((2^j)*q) mod n = n-1 then return 'inconclusive'
        if pow(a, pow(2, j) * q, n) == n-1:
            return 'inconclusive'
        
    return 'composite'

n = int(input('Enter a number: '))
print(test(n))
