'''Demonstrate the use of the else block in a for loop to verify if an item is not present in a sequence.'''

numbers = [10, 25, 30, 45, 60]
target = int(input("Enter number to search: "))

for num in numbers:
    if num == target:
        print(f"{target} Present in the list!")
        break
else:
    print(f"{target} NOT Present in the list")