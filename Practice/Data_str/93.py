'''93. Create a readable database tuple using collections.namedtuple.'''

from collections import namedtuple

Student = namedtuple("Student", ["id", "name", "course"])

s1=Student(1,"Abhishek","BCA")
print(s1)