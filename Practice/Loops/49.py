'''49. Check whether a given integer is a Harshad Number (divisible by the sum of its digits).'''

n=int(input("Enter a Number for check Harshad Number : "))

sum=0
temp=n
while temp>0:
    d=temp%10
    sum+=d
    temp//=10

if n%sum==0:
    print(f"{n} is Harshad Number")
else:
    print(f"{n} is NOT Harshad Number")


