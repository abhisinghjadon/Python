'''99. Group consecutive duplicate elements of a list using itertools.groupby.
'''

from itertools import groupby

data=[1,6,2,4,61,64,91,2,2,1,3,5,42,1,5,2,15,1]
store=[]
for key, group in groupby(sorted(data)):
        group_list=list(group)
        store.append((key, len(group_list),group_list))

#print(store[0])

for x in store:
        print(f"Key : {x[0]:<5}  Recurring Time : {x[1]}   List : {x[2]}")