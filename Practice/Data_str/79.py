'''79. Remove a key from a dictionary using .pop() without raising a KeyError for missing keys.'''

info={
    "name":"Abhishek Thakur",
    "age" : 17,
    "College":"Dharma Samaj Aligarh"
}

print("Try to Delete a key using pop ")

try:
    info.pop("College1") # key not Exist 
except KeyError:
    print("Key Not Exist")
finally:
    print("Program Complete")