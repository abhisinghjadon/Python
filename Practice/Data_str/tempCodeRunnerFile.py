'''75. Create an immutable set using frozenset and attempt to add an element.'''

set={1,2,6,7,58,5,94,94,9256}

frozenset(set)
set.add(5)
# Try:
#     set.add(5)
# Exception: