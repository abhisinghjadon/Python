'''67. Replace all negative values in a list with 0 using list comprehension with an inline if-else statement'''

list=[2,-5,58,-44,-49646,-15,451,4131,741,-854,454110,754]

non_negative= [x if x>0 else 0 for x in list] 
print(non_negative)