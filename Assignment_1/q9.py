'''Ask the user for: Principal (P), Rate (R), Time (T). Convert all to and 
compute simple interest: 
SI = (P ∗ R ∗ T )/100'''

principal=float(input("Enter the Principle :"))
rate=float(input("Enter the Rate :"))
time=float(input("Enter the Time :"))
si=(principal*rate*time)/100
print("SI is ",si ,"and Amount is ",si+principal)