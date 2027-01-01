'''137. Restrict dynamic attribute creation on objects using class-level __slots__ definitions, explaining performance benefits'''

class Person:
    __slots__=("name","course")

    def __init__(self,name):
        self.name=name
       # self.course=course

    def getter(self):
        print("Student Name : ",self.name)
        print("Student Course : ",self.course)

p=Person("Abhishek")
p.course="BCA"
p.getter()

try:
    p.city="Aligarh"
except AttributeError:
    print("City Cann't be insert")