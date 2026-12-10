'''Q9. Write a function that returns True if is a prime number and
otherwise False, using a loop.'''

def check(n):
    if n==1:
        return "1 is Non-Prime or Composite Number"
    elif n<=0:
        return "Prime Number not exist for Negative Numbers"
    else:
        for i in range(2,(n//2)+1):
            if n%i==0:
                return False
        return True    

n=int(input("Enter the Number : "))
print(f"Result : {check(n)}")