'''
Q1. Create a program that:
1. Opens a file  "names.txt" in write mode
2. Writes 5 names (one per line) entered by the user
3. Then opens the same file in read mode and prints all name
'''

with open("names.txt", "w") as f:
    for i in range(1, 6):
        x = input(f"Enter {i} name: ").strip()
        f.write(x + "\n")

print("\nSaved Names:")

with open("names.txt", "r") as f:
    for line in f:
        print(line.strip())