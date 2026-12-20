'''31. Print all odd numbers between 1 and using a for loop with a step parameter in𝑁
range().'''

n=int(input("Enter N : "))
for i in range(1,n+1):
    if i%2!=0:
        print(i,end=" ")