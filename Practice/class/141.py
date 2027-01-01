'''141. Implement mixin classes to inject reusable modular methods across unrelated classes'''

# Normal Inheritance ("is-a" relation): Dog(Animal) → ek Dog, Animal hai.

# Mixin ("can-do" / extra feature): User(JSONMixin, LogMixin) → ek User ko to_json() aur log() karne ki capability mil gayi.

# Mixin class have not any objects(no generally __init__)
# Have method so help another class to provide functionality

class Log():
    def log(self,mess):
        self.mess=mess
        print("Class Name : ",self.__class__.__name__)
        print("Message : ",self.mess)

class User(Log):
    def __init__(self,name):
        self.name=name
        print("User : ",self.name)

class Product(Log):
    def __init__(self,product):
        self.product=product
        print("Product : ",self.product)     

u=User("Abhishek")
u.log("User Create Successfully")

p=Product("Laptop")
p.log("Added Product")