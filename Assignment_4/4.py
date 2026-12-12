'''
Q4. Create a class Shape with a method area(). 
Create subclasses Circle ,Square, Triangle  and Rectangle that override the area() 
method. 

'''
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def Sarea(self):
        pass

class Circle(Shape):
   
   def __init__(self):
    self.side=int(input("Enter the Side of Circle : "))
    
   def Sarea(self):
       area=3.14*self.side*self.side 
       return area

class Rectangle(Shape):
   
    def __init__(self):
       self.width=int(input("Enter the Width of Rectangle : "))
       self.length=int(input("Enter the Length of Rectangle : "))
    
    def Sarea(self):
        area=self.width*self.length
        return area


class Triangle(Shape):

   def __init__(self):
      self.base=int(input("Enter the Base of Triangle : "))
      self.height=int(input("Enter the Height of Triangle : "))

   def Sarea(self):
      area=0.5*self.base*self.height  
      return area

c1=Circle()
print(c1.Sarea())

r=Rectangle()
print(r.Sarea())

t=Triangle()
print(t.Sarea())