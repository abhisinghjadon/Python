'''Concept: Constructor Overloading (with Default Parameters) 
Person 
Q7. Create a class that allows the constructor to work with: 
• name only 
• name + age 
• name + age + address 
that 
As direct constructor overloading (multiple constructors) are not allowed but 
we have to use default parameters to simulate constructor overloading.'''

class Student:
    def __init__(self,name,age=None,address=None):
        self.name=name
        self.age=age
        self.address=address

        print(f"\nStudent Name : {self.name} Age is : {self.age} and Address is {self.address} Create Successfully!.......")

s1=Student("Abhishek")        
s2=Student("Mohit" , 12)
s3=Student("Kajal",23,"Aligarh")