'''Generate the Collatz sequence for any positive starting integer.
'''

#12 -> 6 -> 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1

#logic

# Agar current number even hai → n = n // 2
# Agar current number odd hai → n = 3 * n + 1
# Yeh tab tak repeat karo jab tak n == 1 na ban jaye.


n=int(input("Enter a Number : "))

temp=n


while temp!=1:
    if temp<0:
       print("Please Enter a Possitive Number ")
       break
    print(temp, end=" -> ")
    if temp%2==0:    
     temp//=2
    else:
       temp=(temp*3)+1
print(1)
