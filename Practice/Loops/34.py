'''34. Reverse a given integer mathematically without using string conversions.'''

n=int(input("Enter a Number : "))

if n==0:
    print("Your Number is Zero {0} so reverse is NOT possible")
    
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
   print(f"Reverse of {n} is -{result}")
else:
   print(f"Reverse of {n} is {result}")
      