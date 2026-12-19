'''29. Use pattern matching with guards (if conditions inside case patterns) to match only
even numbers.'''

n=int(input("Enter a Number : "))
print(f"{n} is Even : ",end="")
match n:
    case n if n%2==0:
        print(True)
    case _:
        print(False)
