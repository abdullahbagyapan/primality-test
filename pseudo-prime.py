

def pseudo_prime(base, exp):

    n = pow(base, exp, exp)

    if (n == base):
        return True
    
    return False


print(pseudo_prime(2, 161038))
