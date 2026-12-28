'''106. Explain the LEGB (Local, Enclosing, Global, Built-in) lookup rule with a code example.'''
x = "Global"  # G - Global scope

def outer():
    x = "Enclosing"  # E - Enclosing scope

    def inner():
        x = "Local"  # L - Local scope
        print("(L) Inside inner():", x)
        print("(B) Built-in len():", len("Python"))  # B - Built-in scope

    inner()
    print("(E) Inside outer():", x)

outer()
print("(G) Outside all functions:", x)