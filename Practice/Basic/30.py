'''30. Evaluate a simple mathematical string expression using eval(), explaining the
security risks, and parse coordinates safely without eval().'''

#  expression using eval()
expr = input("Enter a math expression (e.g., 2 + 3 * 4): ")
result = eval(expr)
print(f"Result (using eval): {result}")


'''AI Notes '''

# Security Risk Explanation:
# eval() executes any arbitrary Python code, not just math.
# If a user enters a malicious command like __import__('os').system('rm -rf /'),
# eval() will run it, which can delete files or compromise the system.

'''
#AI Code from Here 

coord_input = input("\nEnter coordinates (e.g., (10, 20)): ")

try:
    x, y = ast.literal_eval(coord_input)
    print(f"Parsed safely -> X: {x}, Y: {y}")
except (ValueError, SyntaxError, TypeError):
    print("Invalid coordinate format! Please enter like (10, 20).")

'''