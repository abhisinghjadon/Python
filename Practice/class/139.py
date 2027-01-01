'''39. Explain and print the Method Resolution Order (MRO) of a multiple inheritance structure using __mro__ or .mro()'''

class A:
    def show(self):
        return "A"

class B(A):
    def show(self):
        return "B"

class C(A):
    def show(self):
        return "C"

class D(C,B):
    
    pass

a=A()
print(f"I am object of Class {a.show()}")

b=B()
print(f"I am object of Class {b.show()}")

d=D()
print(f"I am object of Class {d.show()}")


print(D.__mro__) #return a tupple 
print(D.mro()) #return a list 