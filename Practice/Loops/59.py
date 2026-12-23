''' Remove all duplicate values from a list using a loop while preserving order.'''

list=[245,5,4,78,5,9,1,85,1,41,5,151,1,54,145,1641,154,44,8,2,4]
unique=[]

for i in list:
    if i in unique:
        continue
    else:
        unique.append(i)
unique.sort()
print(f"Unique list : {unique}")