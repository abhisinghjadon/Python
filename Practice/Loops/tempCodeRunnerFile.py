'''50. Generate all prime factors of an integer using a loop'''
n=int(input("Enter a Number for find Prime factors : "))
print(f"Prime Factor {n} : ")
for i in range(2,(n//2)+1):
    check=True 
    for j in range(2,(i//2)+1):
        if i%j==0:
            check=False
            break
    if check==True and n%i==0:
       # print(i,end=" ")
       print(i,end=" ")
    else:
        print(1)