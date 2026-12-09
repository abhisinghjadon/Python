''' Write a function that prints the digits of a number, .
For eg: n=321 , there are 3 digits in it 3, 1 and 2 & we need to print them.'''

def seperate(n):
    #make umber to string 
    s=str(n)
    print(f"{n} have {len(s)} digits ",end=' ')
    for var in s:
        print(var, end=" ")
   
num=abs(int(input("Enter the Number :")))
seperate(num)