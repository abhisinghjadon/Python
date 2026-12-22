'''4. Find the Greatest Common Divisor (GCD) of two numbers using the Euclidean algorithm inside a loop.'''

# WHILE b != 0 DO
#         SET remainder = a MOD b
#         SET a = b
#         SET b = remainder
#     END WHILE


a=int(input("Enter the First Number : "))
b=int(input("Enter the Second Number : "))

a=abs(a) 
b=abs(b) 

print (f"GCD of {a} and {b} is ",end =" ")    
while b!=0:
    rem=a%b
    a=b
    b=rem 
print(a)