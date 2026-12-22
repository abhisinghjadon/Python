'''48. Find the number of trailing zeros in the factorial of a given 𝑁 number .'''

n=int(input("Enter a Number : "))

# if n==1 or n==0:
#     print("Factorial of 1 or 0 is 1")
if n<0:
    print("Factorial is not exist for Negative Numbers")
else:
    fact=1
    for i in range(2,n+1):
        fact*=i
    #print(f"Factorial of {n} is {fact}")    

    count=0
    temp=fact
    while temp%2==0 and temp%5==0:
        count+=1
        temp//=10

    print(f"Factorial of {n} is {fact} and Factorial have {count} Zeros")    
