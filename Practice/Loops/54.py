'''Calculate the power of a base to an exponent ( x^y) recursively.'''

def exo(base,power):
    if power==1:
        return base
    return base*exo(base,power-1)

print(exo(2,5))