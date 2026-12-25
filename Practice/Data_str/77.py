'''77. Retrieve a key's value safely from a dictionary using .get(), providing a default fallback value.'''

info={
    "name":"Abhishek Thakur",
    "age" : 17,
    "College":"Dharma Samaj Aligarh"
}

name=info.get("name")
print(name)