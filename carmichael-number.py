import sympy as sp

def is_carmichael(n):
    if n < 2 or sp.isprime(n):
        return False
    
    factors = sp.factorint(n)  # prime factorization
    
    # condition 1: square-free
    for exp in factors.values():
        if exp > 1:
            return False
    
    # condition 2: (p-1) | (n-1) for every prime divisor
    # Korselt's Theorem
    for p in factors.keys():
        if (n - 1) % (p - 1) != 0:
            return False
    
    return True


for n in range(500, 700):
    if is_carmichael(n):
        print(n)