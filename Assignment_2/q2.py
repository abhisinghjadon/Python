'''Q2. Write a function that takes two integers a and b and prints all even
numbers between them (inclusive).'''

def even(start,last):
 for var in range(start,last+1):
  if var%2==0:
   print(var,end=" ")

start=int(input("Enter Starting Number : "))
last=int(input("Enter Last Number : "))

even(start,last)