'''100. Calculate the running cumulative sums of a list using itertools.accumulate'''

from itertools import accumulate
num=[1,5,74,8,1,4,1,1,1,1,1,6,66,12636,1,6]

Cum_sum=accumulate(num)
sum=list(Cum_sum)
print(sum)
print("Final Sum : ",sum[-1])