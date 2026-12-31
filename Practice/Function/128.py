'''128. Send data dynamically into a running generator using the .send() method. '''

def running_total():
    total=0
    while True:
        num=yield total
        if num is not None:
            total+=num


gen=running_total()
print(next(gen))

print(gen.send(10))
print(gen.send(20))
print(gen.send(30))