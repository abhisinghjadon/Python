'''117. Write a decorator that measures and prints the exact execution time of a function'''

import time as t

def fun():
   for i in range(0,100):
      print("*",end="")
   print()
start=t.time()

fun()

end=t.time()

diff=end-start

print(f"Starting Time : {start}")
print(f"Ending Time : {end}")
print(f"Difference Time : {diff}")