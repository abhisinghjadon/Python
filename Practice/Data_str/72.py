'''Perform union and intersection operations on two sets using both operators (|, &) and methods (.union(), .intersection()).'''
a = {1, 2, 3}
b = {3, 4, 5}

print("-----------Using Operators--------")
print(f'Union : ',a | b)  
print(f'Intersection : ',a & b)  


print("-----------Functions--------")
print(f'Union : ',a.union(b))        
print(f'Intersection : ',a.intersection(b))  