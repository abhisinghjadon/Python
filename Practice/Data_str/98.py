'''98. Generate the Cartesian product of multiple lists using itertools.product'''
from itertools import product

color_of_t_shirt=['Black','Olive_Green','White','Pink']
size=['M','L','S']
prod=product(color_of_t_shirt,size)
list=list(prod)
count=0
for x in list:
    count+=1
    print(f"{count} Type T-shirt : color is {x[0]} and its size is {x[1]}")