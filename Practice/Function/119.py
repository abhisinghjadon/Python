'''119. Use functools.wraps to preserve a decorated function's original metadata
 (name, docstring).'''

from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}...")
        return func(*args, **kwargs)
    return wrapper

@my_decorator
def greet(name):
    """This Function Greet to User"""
    return f"Hello, {name}!"

print(greet("Abhishek"))
print("Function Name:", greet.__name__)
print("Docstring:", greet.__doc__)