'''135. Demonstrate name mangling on private attributes (__var) by trying to access them directly from outside the class.'''

class Student:
    __pri = "I am private Variable"

s = Student()

# 1. Direct access with 'pri' -> AttributeError
try:
    print(s.pri)
except AttributeError as e:
    print("s.pri failed:", e)

#  Direct access with '__pri' -> AttributeError (name mangled)
try:
    print(s.__pri)
except AttributeError as e:
    print("s.__pri failed:", e)

print("Access via mangled name -> works ",s._Student__pri)