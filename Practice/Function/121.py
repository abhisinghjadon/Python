'''Stack multiple decorators on a single function and explain the order of execution.
'''

def decorator_a(func):
    def wrapper(*agrs,**kwagrs):
        print("First Decorator - Before")
        result=func(*agrs,**kwagrs)
        print("First Decorator - After ")
        return result
    return wrapper


def decorator_b(func):
    def wrapper(*agrs,**kwagrs):
        print("Second Decorator - Before")
        result=func(*agrs,**kwagrs)
        print("Second Decorator - After ")
        return result
    return wrapper

@decorator_a
@decorator_b
def greet(var):
    print(f"Hello,{var}")

greet("Abhishek")