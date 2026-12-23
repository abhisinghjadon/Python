'''Calculate the factorial of a number using recursion.'''

def rec(num):
    if num==1:
        return num
    return num*rec(num-1)

n=int(input("Enter a Number : "))
print(f"factorial of {n} is {rec(n)}")