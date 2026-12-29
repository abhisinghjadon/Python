'''114. Write a function that curries a 2-argument function into nested 1-argument functions.'''

def add(a, b):
    return a + b

def curry(func):
    def first(a):
        def second(b):
            return func(a, b)
        return second
    return first

curried_add = curry(add)

print( curried_add(2)(3))

add_two = curried_add(2)
print( add_two(10))