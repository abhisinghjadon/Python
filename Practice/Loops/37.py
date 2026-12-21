'''37. Write an infinite loop that terminates only when the user types "exit" using a break statement.'''

while True:
    char = input("Type something (for exit type exit or quit): ")

    if char.lower().strip() == "exit" or char.lower().strip()=="quit":
        print("\n\n\aExiting.......")
        break
    else:
        print(f"You type : {char}")