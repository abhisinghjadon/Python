'''Q7. Ask the user for a temperature in Celsius (string input). Convert it to , 
then calculate and print temperature in Fahrenheit. 
float 
Conversion formula: FahrenheitTemp = (CelsiusTemp ∗ (9/5)) + 32'''

celsius=float(input("Enter temperature in Celsius:"))
fahrenhite=(celsius*(9/5))+32
print(f'Celsius {celsius} is {fahrenhite} Fahrenhite')