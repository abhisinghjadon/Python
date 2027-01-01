'''138. Implement single-level, multi-level, and multiple inheritance structures'''

class A:
    def __init__(self):
        print("I am class A")

    def intro_a(self):
        return "A"

class B(A):
    def __init__(self):
        super().__init__()
        print("I am class B")

    def intro_b(self):
            return "B"
class C(B):
    def __init__(self):
        super().__init__()
        print("I am class C")

    def intro_c(self):
         return "C"

class D(B, A):
     def __init__(self):
          super().__init__()
          print("I am class D")
     def intro_d(self):
          return "D"
#single class
a=A()
print(a.intro_a())
print()

#single level inheritence A -> B
b=B()
b.intro_a()
print(b.intro_a()," -> ",b.intro_b())
print()

#multilevel inheritence
c=C()
print(c.intro_a()," -> ",c.intro_b()," -> ",c.intro_c())
print()

#Multiple inhertence
d=D()
print(d.intro_a()," + ",d.intro_b()," ==> ",d.intro_d())
