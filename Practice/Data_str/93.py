'''93. Create a readable database tuple using collections.namedtuple.'''

from collections import namedtuple

Student = namedtuple("Student", ["id", "name", "course"])

s1=Student(1,"Abhishek","BCA")
print(s1)

print("ID : ",s1.id)
print("Name : ",s1.name)
print("Course : ",s1.course)