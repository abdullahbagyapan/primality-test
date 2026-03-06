

def lucas_lehmer_primality_test(p):

    if p <= 2:
        raise ValueError("p prime must be greater than 2")

    x = 4
    m = pow(2,p) - 1

    for _ in range(p-2):
        x = (pow(x,2) - 2) % m

    if (x == 0):
        return True
    
    return False


is_prime = lucas_lehmer_primality_test(5)
print(is_prime)