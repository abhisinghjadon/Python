'''108. Double all elements in a list using map() and a lambda function.'''
# marks=[("Abhishek",95),("Amit",85),("Rahul",88),("kajal",21),("Kiran",74)]

num=[7,84,56,874,571,55,65,41,410,4126]
double=list(map(lambda x:x*2,num))
print(double)