'''86. Group a list of words by their starting character using dictionary comprehension and sets.'''



str_list = input("Enter words separated by space: ")
words = str_list.split()  

dic = {}

for var in words:
    first = var[0]
    if first in dic:
        dic[first].append(var)
    else:
        dic[first] = [var]

print(dic)