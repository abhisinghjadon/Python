'''27. Use match-case (Python 3.10+) to classify input types (e.g., string, integer, float)'''

char=input("Enter a Char : ")

match char :
    case str():
        print("Type is String")
    case int():
        print("Type is Intiger")
    case float():
        print("Type is Float")
    case _ :
        print("Enter char is amazing : NOT identify by System Type: ",type(char))