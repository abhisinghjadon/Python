'''1. Create a copy of a nested dictionary using copy.deepcopy() to avoid shared reference bugs.'''

# .copy() (shallow copy) use kiya hai. Shallow copy sirf bahar ki dictionary ki copy banati hai; andar wali nested dictionary ya list ka same memory reference share hota hai.

import copy

info = {
    "name": "Abhishek",
    "course": "BCA",
    "marks": {"python": 85, "dbms": 90}
}

# Deep copy banane ke liye (alag memory reference)
info_deep_copy = copy.deepcopy(info)

# Nested value ko modify karo
info_deep_copy["marks"]["python"] = 98

print("Original  :", info)
print("Deep Copy :", info_deep_copy)