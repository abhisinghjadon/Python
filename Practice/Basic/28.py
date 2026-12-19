'''Implement a simple command parser (e.g., ["move", "left"], ["jump"]) using
pattern matching with variable capture.'''

cmd=input("Enter a Command : ")

data=cmd.lower().split()
#print(data)

match data:

    case ["jump"]:
        print("Jumping.........")

    case['move',direction ] if direction in ["left", "right", "up", "down"]:
        print("Moving ...... ",direction)

    case _:
        print("Unknown CMD.....")
