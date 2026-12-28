'''101. Define a function that accepts an arbitrary number of positional arguments (*args) and keyword arguments (**kwargs).'''

#Note: args aur kwargs sirf standard naming convention hain — asli magic * aur ** lagane se hota hai. Order mein *args hamesha **kwargs se pehle aata hai.

def fun(*args,**kwarfs):
    print("Positional args : ",args)
    print("Keyword args : ",kwarfs)

fun(10,20,30,40,name="Abhishek",course="BCA")