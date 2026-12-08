'''
Take a decimal number as input (like ) and output its: 
45.78 
• integer part - 45 
• fractional part - .78
'''

number = float(input("Enter a Decimal Number : "))
integer = int(number)
decimal = round(number - integer, 10)  # Removes floating-point noise

print(f"Integer part - {integer}")
print(f"Fractional part - {decimal}")



#logic fail
# number=float(input("Enter a Decimal Number : "))
# integer=int(number)
# decimal=number-integer
# print(f"Integer part is {integer} and Decimal part is {decimal}")