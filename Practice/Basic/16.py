'''16. Demonstrate how the and and or operators perform short-circuit evaluation'''

#it means Python check left only first if find result then not require to check another 

c=True and False#check both
print(c)

c=True or False #check only left
print(c)

c=False or True #check both beause left is false
print(c)


#implimentation

n=int(input("Enter a value  divide  (10/x) X : "))
if n != 0 and (10 / n) > 0:
    print(f"Ans (10/{n}): {10 / n}")
else:
    print("Invalid division by zero (short-circuited!)")

if n == 0 or (10 / n) > 0:
    print("OR condition passed safely without crashing!")