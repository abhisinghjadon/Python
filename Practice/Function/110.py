'''110. Calculate the product of all elements in a list using functools.reduce().'''

from functools import reduce

def pro(var):
    product = reduce(lambda x, y: x * y, var)
    return product

print(pro([10,50,54,74,84,52]))