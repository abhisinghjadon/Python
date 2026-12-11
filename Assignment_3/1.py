''' Ask the user for a string and check whether it is a palindrome or not. '''
import string
def palindrome(word):
    if word == word[::-1]:
        return "Yes"
    return "Not"

word=input("Enter a String (word or sentence) check for palindrome : ")
print(f"Given string is {palindrome(word)} Palindrome.")