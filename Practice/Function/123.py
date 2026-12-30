'''Write a generator function that yields squares of numbers up to N'''

def square(n):
    for i in range(1,n+1):
        yield i**2

for num in square(5):
    print(num)