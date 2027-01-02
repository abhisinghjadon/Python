'''145. Override __eq__, __lt__, and __gt__ to support value equality and sorting of custom objects'''
class Student:
        def __init__(self,marks):
                self.marks=marks

        def __eq__(self, other):
                return (self.marks==other.marks)

        def __lt__(self,other):
                return (self.marks < other.marks)

        def __gt__(self,other):
                return (self.marks > other.marks)

s1=Student(81)
s2=Student(75)
s3=Student(75)
s4=Student(94)
print("Student 1 is greater than Student 2 : ",s1>s2 )
print("Student 2 is lesser Student 4 : ",s2<s4 )
print("Student 2 is Equal Student 3 : ",s2==s3  )