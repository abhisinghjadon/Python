'''Find and print all prime numbers within a specified range.'''
end=int(input("Enter the End limit to Print Prime Number  : "))

for i in range(2,end+1):
    check=True 
    for j in range(2,(i//2)+1):
        if i%j==0:
            check=False
            break
    if check==True:
        print(i,end=" ")
    