'''85. Map two lists (keys and values) into a single dictionary using zip() and dictionary comprehension.
'''
key=['name','course','age']
value=['Abhishek','BCA',17]

data={k:v for k,v in zip(key,value)}

print(data)