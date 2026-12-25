'''74. Remove an element from a set using .remove() and .discard(). Explain the
difference when the element is missing'''

set={1,2,3}
#remove send error if element not found 
# print(set.remove(2))
# print(set.remove(5))

# And discard is not send any error if element not found
set.discard(2)
print(set)
set.discard(5)
print(set)