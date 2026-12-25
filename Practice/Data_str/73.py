'''Find the difference between Set A and Set B and the symmetric difference.'''

#symmetric difference= full set union - common element 

set1={1,2,3}
set2={3,7,4,5}

diff = set1 - set2  
print("Difference (set1 - set2):", diff)

a=set1.union(set2)
b=set2.intersection(set1)

print(f"Symmetric Difference (set1 - set2) : ",a-b)

print(f"Using ^ operator : ",set1^set2)