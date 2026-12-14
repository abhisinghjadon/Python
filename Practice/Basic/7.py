'''7. Show the behavior of calling bool() on values like 0, "", [], {}, None, and
non-empty structures.
'''

n=0
print(f"Boolen value for {n} is {bool(n)} and type is {type(n)}")

n=""
print(f"Boolen value for {n} is {bool(n)} and type is {type(n)}")

n={}
print(f"Boolen value for {n} is {bool(n)} and type is {type(n)}")

n=()
print(f"Boolen value for {n} is {bool(n)} and type is {type(n)}")

n=None
print(f"Boolen value for {n} is {bool(n)} and type is {type(n)}")