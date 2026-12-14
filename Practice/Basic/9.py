'''Check if a given string contains only numerical digits using a string method.
'''

var=input("Enter a String : ").strip()

if var.isdigit():
    print("String Contain only Digits")
else:
    print("String Contain Not only Digits")
    