'''91. Create a dictionary that automatically initializes missing keys to an empty list using collections.defaultdict.'''

from collections import defaultdict

pairs = [("math", "Amit"), ("science", "Riya"), ("math", "Abhishek")]

grouped = defaultdict(list)

for subject, name in pairs:
    grouped[subject].append(name)

print(dict(grouped))