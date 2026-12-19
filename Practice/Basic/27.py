'''27. Use match-case (Python 3.10+) to classify input types (e.g., string, integer, float)'''

user_input = input("Enter a value: ").strip()

if user_input.isdigit():
    value = int(user_input)
elif user_input.replace('.', '', 1).isdigit() and '.' in user_input:
    value = float(user_input)
else:
    value = user_input

match value:
    case int():
        print("Type is Integer")
    case float():
        print("Type is Float")
    case str():
        print("Type is String")