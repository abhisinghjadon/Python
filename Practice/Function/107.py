'''107. Use a lambda function inside list.sort() to sort a list of tuples by their second element'''

data=[("Abhishek","BCA"),("Mohit","BCA"),("Kajal","BCA"),("Amit","BCA")]

data.sort(key=lambda x: x[0])

print(data)

#name ke acc sort karega 