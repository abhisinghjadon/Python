'''140. Resolve MRO lookup conflicts (Diamond Problem) using super().'''

class A:
    def __init__(self):
        print("Calling..... A")

class B(A):
    def __init__(self):
        print("B Start")
        super().__init__()
        print("B End")

class C(A):
    def __init__(self):
        print("C Start")
        super().__init__()
        print("C End")

class D(B,C):
  def __init__(self):
    print("D Start")
    super().__init__()
    print("D End")

d=D()
