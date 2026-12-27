'''95. Infinite cycle through a list using itertools.cycle'''

from itertools import cycle

colors = ["Red", "Yellow", "Green"]

c=cycle(colors)

count=0
#print 7 times items from list 
for x in c:
    if count == 7:
        break
    print(count+1," : ",x)
    count += 1