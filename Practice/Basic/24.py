'''24. Assign a fallback value to a variable if another variable is None using an inline
conditional expression.'''

num = None
default = 0.10

result = num if num is not None else default

print(result)  # Output: 0.10