'''Check if a given year is a leap year.
'''

year=int(input('Enter Year : '))

if year % 4==0:
    if year%100==0:
        if  year % 400==0:
            print(f"{year} is Leap Year")
        else:
            print(f"{year} is NOT Leap Year")
    else:
            print(f"{year} is Leap Year")
else:
            print(f"{year} is NOT Leap Year")
     