'''36. Implement getters, setters, and deleters cleanly using the @property decorator.'''

class Student:
    def __init__(self, name):
        self.name = name  

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value

    @name.deleter
    def name(self):
        print(f"Deleting name: {self._name}")
        del self._name

s = Student("Abhishek")
print("Name :", s.name)   

s.name = "Rohan"       #set new name
print("Name :", s.name)   

del s.name              # delete student name
#print("Name :", s.name)   
