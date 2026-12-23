'''Generate the Fibonacci Nth number using recursion.'''

def febo(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return febo(n - 1) + febo(n - 2)


n = int(input("Enter N: "))

if n <= 0:
    print("Please enter a positive integer (N >= 1).")
else:
    print(f"Fibonacci term {n} is: {febo(n)}")