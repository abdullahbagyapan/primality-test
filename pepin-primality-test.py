

def pepin_primality_test(n):

    f = pow(2, pow(2,n)) + 1

    n = pow(3, ((f - 1) // 2), f)

    if (n == f - 1):
        return True
    
    return False
    

print(pepin_primality_test(2))
