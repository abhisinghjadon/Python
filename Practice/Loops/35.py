'''Check if an integer is a Palindrome mathematically without string conversions.'''

n=int(input("Enter a Number : "))


if n==0:
    print("Your Number is Zero {0} so NOT possible to check number is Palindrome")
    
elif n<0:
    temp=abs(n)
    result=0

else:
    temp=n
    result=0


while temp>0:
 d=temp%10
 result*=10
 result+=d
 temp=temp//10

if n<0:
   result*=-1

if n==result:
   print("Number is Palindrome")
else:
   print("Number is NOT Palindrome")
   
      