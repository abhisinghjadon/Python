'''
18. Find the largest of three numbers using logical operators (and, or).
'''

a=int(input("Enter First Number : "))
b=int(input("Enter Second Number : "))
c=int(input("Enter Third Number : "))

if a>=b and a>=c:
    print("First Number is greater")
elif b>=a and b>=c:
    print("Second Number is greater")
else:
    print("Third Number is greater")