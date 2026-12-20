'''33. Output the Fibonacci sequence up to N terms.'''
#  0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...

n=int(input("Enter the Number of terms : "))

a=0
b=1
c=a+b
if n==1:
    print(a)
elif n==2:
    print(a,b)
else:
    print(a,b,end=" ")
    for i in range(3,n+1):
     print(c,end=" ")
     a=b
     b=c
     c=a+b