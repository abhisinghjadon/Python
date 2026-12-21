'''38. Iterate through a list of numbers, printing only positive values and skipping negatives
using continue.'''

list = [2,6,-4,6,33,-79,958,-89,92,859,-94]
print("Possitive Number in list is : ",end =" ")
for i in list:
    if i > 0:
        print( i,end=" ")
    else:
        continue