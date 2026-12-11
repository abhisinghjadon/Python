'''Write a program that takes a string from the user and prints the number of spaces in
the string.'''

str=input("Enter a Sting : ")
count=0

for ch in str:
    if ch == " ":
        count+=1

print(f"No of Space in {str} is {count}")