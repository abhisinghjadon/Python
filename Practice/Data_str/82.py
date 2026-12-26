'''Filter a dictionary to include only key-value pairs where the value is an even number using dictionary comprehension'''

dict={"a": 1, "b": 2, "c": 3, "d": 4, "e": 5, "f": 6}
new={}

# #used by loop 
# for key,value in dict.items():
#     if value%2==0:
#         new.setdefault(key)   

# print(new)

# used by com.

direct={k:v for k,v in dict.items() if v%2==0}
print(direct)