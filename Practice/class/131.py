'''131. Demonstrate the difference between instance variables and class-level variables.'''

class Student:
    course="BCA"

    def __init__(self,name):
        self.name=name

s1=Student("Abhishek")
s2=Student("Mohit")

print(f"Class Variable for S1 and S2 Variable : {s1.course} and {s2.course}")
print(f"Instance Variable for S1 and S2 Variable : {s1.name} and {s2.name}")