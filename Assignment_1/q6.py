"""Q6. Write a program to swap values of two numbers entered by the user. 
"""
first=int(input("Enter First Number : "))
second=int(input("Enter Second Number : "))
print(f"Before swapping First Number is {first} and second is {second}")

# #using third variable 
# temp=first
# first=Second
# Second=temp
# print(f"After swapping First Number is {first} and second is {second}")

#without use of third variable  
first=first+second 
second=first-second  
first=first-second
print(f"After swapping First Number is {first} and second is {second}")