''' Merge two lists together using concatenation + and using extend()'''

list1=[10,20,30]
list2=[40,50,60]

print("String concatenation with '+' : ",list1+list2)
list1.extend(list2)
#print(list1)
print("String concatenation with 'Extend()' : ",list1)