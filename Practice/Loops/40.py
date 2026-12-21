'''Print a diamond star pattern using nested loops.'''
n=int(input("Enter Number of lines in pyramid : "))
for i in range(1,n+1):
    for j in range(n,i-1,-1):
            print(" ",end=" ")
    for k in range(1,2*(i)):
        print("*",end=" ")
    print('\n')

for i in range(n-1,0,-1):
    for j in range(n,i-1,-1):
            print(" ",end=" ")
    for k in range(2*(i)-1,0,-1):
        print("*",end=" ")
    print('\n')