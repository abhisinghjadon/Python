'''78. Merge two dictionaries using the union operator | (Python 3.9+) and using the .update() method'''

dic1={
    "name":"Abhishek Thakur",
    "course":"BCA"
}

dic2={
    "age":17,
    "college":"Dharma Samaj College"
}

print("Merge Dictionary with operator : ",dic1 | dic2)
dic1.update(dic2)
print("Merge Dictionary with update   : ",dic1)