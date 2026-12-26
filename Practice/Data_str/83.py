'''83. Swap the keys and values of a dictionary using dictionary comprehension'''

data={"a": 1, "b": 2, "c": 3, "d": 4, "e": 5, "f": 6}

reverse={v:k for k,v in data.items()}
print(reverse)