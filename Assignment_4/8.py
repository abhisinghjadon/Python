'''
Concept: Instance & Class Attributes 
Q8. Create a class with: 
Player 
• a class variable player_count 
• instance variables name and level 
Track how many players were created.
'''

class Player:
    player_count=0

    def __init__(self,name,level):
        self.name=name
        self.level=level
        Player.player_count+=1

    def display(self):
        print('\n','*'*20)
        print("Player Name : ",self.name)
        print("Player Level : ",self.level)
        print("Total Player Now: ",Player.player_count)

p=Player("Ram",4)
p.display()
p1=Player("Shyam",3)
p1.display()