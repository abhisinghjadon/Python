'''102. Write a function with both positional-only (/) and keyword-only (*) parameters in the signature'''
def calc(a, b, /, *, op):
    if op == "add":
        return a + b
    elif op == "sub":
        return a - b
    elif op == "mul":
        return a * b
    elif op == "div":
        return a / b if b != 0 else "Division by zero!"
    else:
        return "Invalid operation"


print(calc(10, 5, op="add"))
print(calc(10, 5, op="mul"))


# calc(a=10, b=5, op="add")   # TypeError: positional-only
# calc(10, 5, "add")          # TypeError: keyword-onl