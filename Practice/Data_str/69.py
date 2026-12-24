'''69. Demonstrate the use of the asterisk * operator to unpack remaining elements of a tuple into a list.'''

t = (10, 20, 30, 40, 50)
print("Original tuple:", t)

first, *rest = t
print("\nCase 1 (first, *rest):")
print("first =", first)
print("rest  =", rest)

first, *middle, last = t
print("\nCase 2 (first, *middle, last):")
print("first  =", first)
print("middle =", middle)
print("last   =", last)

*start, last = t
print("\nCase 3 (*start, last):")
print("start =", start)
print("last  =", last)

# Edge case: Jab koi remaining element na bache
a, b, *empty_rest = (1, 2)
print("\nEdge Case (no remaining elements):")
print("empty_rest =", empty_rest)