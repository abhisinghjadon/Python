'''134. Check object relationships using isinstance() and issubclass()'''

# isinstance(obj,classname) check kerta hai object class ka hai ya nhi or true/false return kerta hai 

# issubclass(childclass,parentclass) check class between relation

class Animal :
    def __init__(self):
        pass

class Dog (Animal):
    def __init__(self):
        super().__init__()

d1=Dog()
print(f"Is d an instance of Dog?: {isinstance(d1,Dog)}")
print("Is d an instance of Animal?: ",isinstance(d1,Animal))
print("Is Dog a subclass of Animal?: ",issubclass(Dog,Animal))
print("Is Animal a subclass of Dog?: ",issubclass(Animal,Dog))