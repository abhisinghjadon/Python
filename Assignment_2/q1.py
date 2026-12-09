'''
1. Write a program that takes Salary as input. Using conditional statements,
calculate the final tax rate based on these rules:
• If salary < 30,000 → 5%
• If salary is 30,000–70,000 → 15%
• If salary > 70,000 → 25%
'''


salary=float(input("Enter Your salary :"))

if salary<3000:
    print(f"Your tax {(salary*5)/100} amount on {salary} salary amount")
elif salary<70000 and salary>30000:
    print(f"Your tax {(salary*15)/100} amount on {salary} salary amount")
else:
    print(f"Your tax {(salary*25)/100} amount on {salary} salary amount")
