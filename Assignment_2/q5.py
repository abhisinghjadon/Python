'''Write a function to return the sum of digits of a number,n'''
def sum(n):
    s=str(n)
    sum=0
    for var in s:
        sum+=int(var)
    return sum 

num=int(input("Enter the Number: "))
print(f"sum of {num} digits is {sum(abs(num))}")