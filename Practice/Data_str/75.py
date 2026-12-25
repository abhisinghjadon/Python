'''75. Create an immutable set using frozenset and attempt to add an element.'''

num={1,2,6,7,58,5,94,94,9256}

fs=frozenset(num)
# fs.add(500)

try:
    fs.add(5)
except AttributeError:
    print("Attribute Error Occur")
finally:
    print("Pogram Complete")
