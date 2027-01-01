'''42. Implement abstract classes and abstract methods using the abc module.'''

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound():
        pass

class Dog(Animal):
    def sound(self):
        return ("Bark..    Bark..")

class Cat(Animal):
    def sound(self):
        return ("Meow...  Meow...")

c=Cat()
print("Cat : ",c.sound())

d=Dog()
print("Dog : ",d.sound())