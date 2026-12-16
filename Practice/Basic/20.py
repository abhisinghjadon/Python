'''20. Categorize a student's score into grades (A, B, C, D, F) using dynamic if-elif-else
branches.'''

marks=int(input("Enter Total Marks Precentage in Intiger : "))

if marks>100 or marks < 0:
    print("Invalid Percentages (min : 0 and max : 100)")
elif marks <=100 and marks>80:
    print(f"{marks} : Grade A")
elif marks <=80 and marks>60:
    print(f"{marks} : Grade B")
elif marks <=60 and marks>40:
    print(f"{marks} : Grade C")
elif marks <=40 and marks>33:
    print(f"{marks} : Grade D")
else:
    print(f"{marks} : Grade F (Fail)")

