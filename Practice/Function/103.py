'''103. Demonstrate type hinting in function signatures for parameters and return types.'''

# fix code 

def format_user(name: str, age: int) -> str:
    return f"Name: {name}, Age: {age}"

def calculate_average(marks: list[int]) -> float:
    return sum(marks) / len(marks)

# Valid calls
print(format_user("Abhishek", 20))
print("Average:", calculate_average([85, 90, 78]))

# Runtime par hints check karne ke liye
print("Annotations:", format_user.__annotations__)

# My code 
# def check(var: str) -> str:
#     return f"Hello, {var}"


# print(check(106))
# print(check("Abhishek"))


