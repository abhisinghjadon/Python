'''115. Implement partial function applications using functools.partial.'''

from functools import partial

def add(a,b):
    return(a+b)

add_five = partial(add, 5)
print(add_five(10))