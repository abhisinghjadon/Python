'''84. Generate a dictionary of word frequencies from a list of words.'''

data=["apple", "banana", "apple", "orange", "banana", "apple"]

dict={}

freq = {}

# for word in data:
#     freq[word] = freq.get(word, 0) + 1

# print(freq)

for word in data:
    if word in dict:
        dict[word]+=1
    else:
        dict[word]=1

print(dict)

    