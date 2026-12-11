'''Given a list, print all elements that appear more than once in the list'''

nums = [1, 4, 5, 6, 7, 1, 3, 5, 32, 1, 2, 34, 5, 6, 4, 2]

once = set()
duplicate = set()

for item in nums:
    if item in once:
        duplicate.add(item)
    else:
        once.add(item)

print("Duplicate elements:", duplicate)
