import random


def miller_primality_test(n, a):

    d = n - 1
    s = 0
    
    while d % 2 == 0:
        d //= 2
        s += 1

    x = pow(a, d, n)

    if x == 1 or x == n-1:
        return True

    for _ in range(s-1):
        x = pow(x, 2, n)
        if x == n-1:
            return True

    return False


def miller_rabin_primality_test(n, k):

    # pre-conditions
    if n < 2:
        return False
    if n in (2,3):
        return True
    if n % 2 == 0:
        return False
    

    for _ in range(k):
        a = random.randrange(2, n-1)
        
        if (miller_primality_test(n, a) == False):
            return False
        
        continue
    
    return True



