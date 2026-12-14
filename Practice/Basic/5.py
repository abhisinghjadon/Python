'''Swap the values of two variables using tuple unpacking without introducing a temporary third variable.'''
a=10
b=62

print(f"Before swapping : a is {a} and b is {b} ")

a=a+b
b=a-b
a=a-b

print(f"After swapping : a is {a} and b is {b} ")