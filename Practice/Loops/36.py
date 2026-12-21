'''36. Check if an integer is an Armstrong number of 3 digits, and generalize it for any -digit 𝑁 integer.'''

# n=int(input("Enter a Number : "))

# #for 3 digit check 
# if n<0:
#     temp=abs(n)
#     sum=0

# else:
#     temp=n
#     sum=0


# for i in range(1,4):
#     d=temp%10
#     temp=temp//10
#     sum+=d**3

# if sum == n or (sum)*-1==n:
#     print("Number is Armstrong")
# else:
#     print("Number is NOT Armstrong")


'''for generally check'''

n=input("Enter a Number : ").strip()
if n.isdigit():
    len=len(n)
    num=int(n)
    if num>0:
     temp=num
    else:
     temp=abs(num)

    sum=0

    for i in range(1,len+1):
      d=temp%10
      temp//=10
      sum+=d**len

    if num==sum :
      print("Number is Armstrong")
    else:
      print("Number is NOT Armstrong")
      

else:
  print("Number is not Valid Possitive Integer") 