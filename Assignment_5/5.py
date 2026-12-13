'''Q5. Write a program that tries to open "data.txt"
in read mode. If the file does not 
exist, catch the exception and print "File not found!"'''

try:
    with open("data.txt","r") as f:
        print(f.read())
except FileNotFoundError:
    print("File Not Found in Folder")     
else:
    print("File read Successfully")
finally:
    print("Program is Complete")    



    #All 5 Basic Assignment is