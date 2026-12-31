'''129. Build a data processing pipeline by chaining multiple generator expressions together.'''

nums=range(1,11)

even=(x for x in nums if x%2==0)

squares=(x**2 for x in even)
formatted=(f"Result : {x}" for x in squares)
for items in formatted: print(items)