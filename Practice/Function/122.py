'''122. Create a class-based decorator using the __call__ magic method.'''

class log:
    def __init__(self,func):
        self.func=func
        self.count=0

    def __call__(self, *agrs, **kwagrs):
        self.count+=1
        print("Before function Calling "+ self.func.__name__)

        result=self.func(*agrs,**kwagrs)
        print("After Function calling "+self.func.__name__)
        return result
@log
def greet(var):
    print(f"Hello, {var}")

greet("Abhishek")