'''97. Flatten a nested list of lists using itertools.chain.'''

from itertools import chain

two_d=[[10,20],[30,33],[40,50]]

# one_d=chain.from_iterable(two_d)

one_d=chain(*two_d)

print(list(one_d))