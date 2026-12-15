'''13. Check if a number is even or odd using the bitwise AND & operator instead of the
modulo operator.'''

num=int(input("Enter a intiger : "))

if num & 1 ==0:
    print("Number is Even")
else:
    print("Number is Odd")