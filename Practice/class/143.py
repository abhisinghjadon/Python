'''143. Implement duck typing by creating unrelated classes with identical method names and executing them inside a unified runner'''

class Duck:
    def speak(self):
        print( "Quack")

class Dog:
    def speak(self):
        print( "Bark")

class Robot:
    def speak(self):
        print( "Beep Boop")

def run_all(entity):
        entity.speak()

    
items=[Duck(),Dog(),Robot()]
for obj in items: run_all(obj)
