'''130. Traverse a list while tracking the index position using enumerate(), and check conditions with any() and all()'''

data=[10,20,30,40,50,60]

for ind,val in enumerate(data,start=1):
    print(f"Index [{ind}] : {val}")

cond=20
print(f" Any Data item is greater than {cond} : {any(x>cond for x in data)}")
