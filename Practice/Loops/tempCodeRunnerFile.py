'''Check if a given integer is a Prime Number.'''

number=int(input("Enter a Number : "))

check=False
for i in range(2,(number//2)+1):
    if number%i==0:
       check=True
       break

if check ==True:
 print("Number is not Prime")
else:
 print("Number is Prime")
   