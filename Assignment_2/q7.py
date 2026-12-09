'''Q7. Design a program to continuously input a number from user & print if it is
positive or negative until the user enters “Quit”.'''


while True:
    num=input("Enter the number: ")
    if num=='quit'or num=="QUIT" or num=="Quit":
     print("Thankyou for use this program")
     break
    elif float(num)>0:
     print("Positive Number \nfor exit input quit/Quit/QUIT")
    
    elif float(num)<0:
     print("Negative Number \nfor exit input quit/Quit/QUIT")
    
    else:
        print("Invalid Input")