'''Q3. Create a class 
Student 
with private attributes _name, _roll_no, and _marks. 
Provide getter and setter methods with validation (e.g., marks cannot be 
negative, roll number has to be between 1 & 100 & name cannot be empty).
'''

class Student:
    roll_no=1
    
    def __init__(self):
        self._name=input("Enter Student Name: ")
        self._roll_no=Student.roll_no
        print("Student Create Sucessfully")

    def set(self):
        self.result={}
        m1=int(input("Enter marks Sub1 : "))
        if m1 <0 :
            m1=None
            print("Marks not Negative so subject Sub1 not save marks")
        m2=int(input("Enter marks Sub2 : "))
        if m2 <0 :
            m2=None
            print("Marks not Negative so subject Sub2 not save marks")
        self._s1=m1
        self._s2=m2
        
    def get(self):
        print("-"*25)
        print(f"\nStudent Name : {self._name}")
        print(f"Student Roll No : {self._roll_no}")
        print(f"{self._name} have marks in Sub1 : {self._s1}")
        print(f"{self._name} have marks in Sub2 : {self._s2}\n")
        print("-"*25)


stu1=Student()        
Student.set(stu1)
Student.get(stu1)