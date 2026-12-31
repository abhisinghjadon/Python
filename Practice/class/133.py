'''133. Create a class containing @classmethod and @staticmethod methods and explain their differences'''

class Student:
    school="My School"

    def __init__(self,name,age):
        self.name=name
        self.age=age

    @classmethod
    def change_school(cls,new_name):
        cls.school=new_name #update cls

    @staticmethod
    def is_valid_age(age):
        return 5<=age<=100

s1=Student("Abhishek",20)
print("School Name : ",s1.school)
#change school
Student.change_school("XYZ School")
print(f"Student Name is {s1.name} and School is {s1.school}")

print("Class age check with object pass : ",Student.is_valid_age(s1.age))   
print("Class Age check : ",Student.is_valid_age(3))        # False call withou object
print("Object Age check : ",s1.is_valid_age(20))          