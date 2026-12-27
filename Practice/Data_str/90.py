'''90. Count occurrences of elements in a list using collections.Counter() and find the most common elements.'''
from collections import Counter

collection=['apple','banana','apple','fig','date','apple','banana','date','apple']
count=Counter(collection)
print(count.most_common(1))