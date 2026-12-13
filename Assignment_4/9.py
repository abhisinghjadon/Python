'''
Concept: Multiple Inheritance 
Q9. Create the following classes: Herbivore , Carnivore , 
with some attributes & methods. 
Then create a class Bear that inherits from all the above 
classes to showcase how multiple inheritance works. 
'''

class Herbivore:
    def __init__(self,plant="Fruit, Grass, Leaves"):
        self.plant=plant

    
class Carnivore:
    def __init__(self,meat="Meat, Fish"):
        self.meat=meat

class Omnivore(Herbivore,Carnivore):   
    def __init__(self):
        Herbivore.__init__(self)
        Carnivore.__init__(self)

    def eat(self):
        print("Bear Eat :",self.plant,"AND",self.meat )
bear=Omnivore()
bear.eat()
