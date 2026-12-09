'''Q6. Write a program to print all numbers from 1 to 100 that are divisible by both 3
and 5.'''

for var in range(1,101):
    if(var%3==0 and var%5==0):
        print(var,end=" ")
