'''15. Check if a given integer is a power of 2 using a bitwise expression.'''

n=int(input("Enter a intiger : "))

if n > 0 and (n & (n - 1)) == 0:
    print("Number is Power of Two")
else:
    print("Number is Not Power of Two")