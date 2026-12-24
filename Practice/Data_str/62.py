'''Explain list mutability by creating a copy of a list using = vs using .copy().'''

num=[10,20,30,40,50,60,70,80,90,100]

num_copy=num.copy()

print(f"Original List : {num}")
#mutable
num[5]=150

#copy
print(f"Update List : {num}")
print(f"Copy List : {num_copy}")# not update in list