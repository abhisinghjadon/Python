'''Q8. Letʼs create a Simple Calculator that performs arithmetic operations. Create
a function calculator(a, b, operation) that performs addition, subtraction,
multiplication, or division based on the operation parameter.
operation parameter can have values +,-,*,/ 
'''

while True:
    num1=float(input("Enter the First Number: "))
    num2=float(input("Enter the Second Number: "))
    opp=input("Enter the Operator (+,-,*,/)")
    op=opp.lower()
    match op:
        case '+':
            print(f"Addition of {num1} + {num2} is {num1+num2}")
        case '-':
            print(f"Subtraction of {num1} - {num2} is {num1-num2}")
        case '*':
            print(f"Product of {num1} * {num2} is {num1*num2}")
        case '/':
            print(f"Quotient of {num1} / {num2} is {num1/num2}")
        case 'exit':
            print("Thankyou for use this Program")   
            break
        case _ :
            print("Enter operator is invalid Please Choose correct Operator")