'''Check if an integer is a Perfect Number (sum of proper divisors equals the number itself, e.g., 6).'''

num=int(input("Enter a Number for check Perfect Number: "))
n=abs(num)

div=[]

for i in range(1,(n//2)+1):
    if n%i==0:
        div.append(i)
#print(div)
sum=0
for i in div:
  sum+=i
  
if sum==n:
    print(f"{num} is Perfect Number ")
else:
    print(f"{num} is not Perfect Number")