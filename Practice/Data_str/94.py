'''94. Combine multiple dictionaries into a single lookup chain using collections.ChainMap.'''

from collections import ChainMap

dicr1={'a':10,'b':20,'c':30}
dicr2 = {'a': 10, 'b': 40, 'c': 30, 'd': 50}

data=ChainMap(dicr1,dicr2)

#print(data)
print("Data[a] : ",data['a'])
print("Data[b] : ",data['b'])
print("Data[c] : ",data['c'])
print("Data[d] : ",data['d'])