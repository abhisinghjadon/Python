'''Print a symmetric pyramid star pattern using nested loops.'''

n=int(input("Enter Number of lines in pyramid : "))

for i in range(0,n):
    for j in range(n,i-1,-1):
            print(" ",end=" ")
    for k in range(1,2*(i)+2):
        print("*",end=" ")
    print('\n')