'''8. Take a single character input from the console and print its decimal ASCII value using
ord(), and convert an ASCII code back using chr().'''

var=input("Enter a Character : ").strip()

print(f"ASCII value for char is {ord(var)} and char is {chr(ord(var))}")