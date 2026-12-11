''' Given a tuple of integers, create
A tuple of all even numbers
A tuple of all odd numbers
'''



odd=()
even=()

while True:
    num = input("Enter the Number or type EXIT for Quit Program: ").strip()

    if num.lower() == "exit":
        break
    elif num.lstrip("-").isdigit():
        n = int(num)
        if n % 2 == 0:
            even += (n,)
        else:
            odd += (n,)
    else:
        print("Invalid Number")

print("Even tuple:", even)
print("Odd tuple:", odd)