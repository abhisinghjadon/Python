'''26. Evaluate a progressive tax bracket calculation based on salary inputs.'''

salary=int(input("Enter Your salary : "))

if salary<=1_00_000:
    print (f"0% Tax : \nTax Amount is {0}")
elif 1_00_000 < salary <=5_00_000:
    print (f"10% Tax : \nTax Amount is {salary*0.1}")
elif 5_00_000 < salary :
    print (f"20% Tax : \nTax Amount is {salary*0.2}")
else:
    print (f"30% Tax : \nTax Amount is {salary*0.3}")
