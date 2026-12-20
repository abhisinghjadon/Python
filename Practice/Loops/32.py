'''Calculate the factorial of a number using a loop.'''

n=int(input("Enter N for calculate factorial : "))
if n<0:
    print("Factorial is not exist for Negative Number ")
elif n==0 or n==1:
    print(f"Factorial for {n} is : 1")
else:
   pro=1
   for i in range(1,n+1):
    pro*=i
   print(f"Factorial for {n} is : {pro}")
        
