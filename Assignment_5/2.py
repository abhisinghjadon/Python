'''Q2. Create a program that:
1. Opens a file  "log.txt" in append mode
2. Adds a new log entry (like "Program run successfully")
3. Opens the file in read mode and prints all logs
'''
with open("log.txt","a") as f:
    while True:
        new=input("Enter new log or exit write false: ")
        if new.lower()=='exit':
            break
        f.write(new+'\n')

with open("log.txt","r") as f:
 print("--------------All LOG'S of log.txt ---------------- ")
 print(f.read())