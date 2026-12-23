'''Find the second largest element in a list using a single loop.'''
list=[7,8,2,4,17,9,6,25,89,147,45]

lar=0
sec_lar=0
for i in list:
    if i>lar:
        sec_lar=lar
        lar=i

print(f"Largest Number is {lar} and Second Largest is {sec_lar}")