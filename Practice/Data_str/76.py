'''76. Create a set using set comprehension of characters from a string, excluding vowels'''

vowels={'a','e','i','o','u','A','E','I','O','U'}

string=input("Enter a String : ")

# left_from_vowels=set()

left_from_vowels = {char for char in string if char not in vowels}
# for char in string:
#     if char not in vowels:
#         left_from_vowels.add(char)

print(left_from_vowels) 