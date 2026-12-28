'''105. Modify a global variable inside a function using global, and modify an outer nested variable using nonlocal'''

def modify():
    global x
    x = 50
    y = 100  
    print(f"Inside function  x: {x}, y: {y}")

x = 10
y = 20
print(f"Before  x: {x}, y: {y}")
modify()
print(f"After   x: {x}, y: {y} here Y is not change because this is local variable")