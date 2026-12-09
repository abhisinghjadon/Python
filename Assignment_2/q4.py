'''Write a function to return the count the number of digits in a number, n'''

def count(n):
    return len(str(abs(n)))

num=int(input("Enter the Number: "))
print(f"{num} have {count(abs(num))} digits")