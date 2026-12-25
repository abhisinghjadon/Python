'''Compare the memory usage of a list vs a tuple with identical elements using sys.getsizeof().'''

import sys 

list=[1,2,3,4,5,6,7,8,9,10]
tuple=(1,2,3,4,5,6,7,8,9,10)

print(f"Size of List : ",sys.getsizeof(list))
print(f"Size of Tuple : ",sys.getsizeof(tuple))