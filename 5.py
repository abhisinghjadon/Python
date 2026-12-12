'''Q5. Create a base class Vehicle with attributes like brand and model. 
Create two subclasses Car and Bike that add extra attributes - seats (in Car) & 
engine_cc (in Bike). '''

from abc import ABC ,abstractmethod
class vehical:
    @abstractmethod
    def __init__(self,brand,model):
            self.model=model
            self.brand=brand
    def display(self):
         print(f"Brand : {self.brand:<10} Model : {self.model:<10}")
        

class car (vehical):
    def __init__(self,brand,model,seat,engine):
        super().__init__(brand,model)
        self.seat=seat
        self.engine=engine

    def display(self):
        print('-'*25)
        super().display()
        print(f"Engine CC: {self.engine}cc Seat : {self.seat:<10} ")
        print('-'*25)
        
class bike (vehical):
    def __init__(self,brand,model,engine):
            super().__init__(brand,model)
            self.engine=engine

    def display(self):
            print('-'*25)
            super().display()
            print(f"Engine CC: {self.engine:}cc ")
            print('-'*25)

c1=car("Mahindra","Scorpio",7,2200)
c1.display()

b1=bike("Royal Enfield","Bullet",350)
b1.display()