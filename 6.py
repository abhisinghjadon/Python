'''
Concept: Abstraction 
Q6. Create an abstract class Employee calculate_salary(). 
Create subclasses , Intern with an abstract method FullTimeEmployee and ContractEmployee that
implement the method differently.

'''

from abc import ABC ,abstractmethod

class Employee(ABC):
    def __init__(self,name):
        self.name=name

    @abstractmethod
    def calculate_salary():
        pass


class Intern(Employee):
    def __init__(self, name,salary):
        super().__init__(name)
        self.salary=salary
        print("\nIntern Employee Create Successfully!.......")

    def calculate_salary(self):
        return self.salary+1000+(self.salary*0.15)  #1000bonus + 15% increment       

class Fulltime(Employee):
    def __init__(self, name,salary):
        super().__init__(name)
        self.salary=salary
        print("\nFulltime Employee Create Successfully!.......")

    def calculate_salary(self):
        return self.salary+1000+(self.salary*0.25)   # 25% increment  +1000 Bonus
    
class Contract(Employee):
    def __init__(self, name,salary):
        super().__init__(name)
        self.salary=salary
        print("\nContract Employee Create Successfully!.......")

    def calculate_salary(self):
        return self.salary+3000+(self.salary*0.05)   # 5% increment  +3000 Bonus


i=Intern("Rahul",40_000)
print(f"Intern Employee Salary : {i.calculate_salary()}\n")

f=Fulltime("Abhishek",5_00_000)
print(f"Fulltime Employee Salary : {f.calculate_salary()}\n")

c=Contract("Prashant",80_000)
print(f"Contract Employee Salary : {f.calculate_salary()}\n")
