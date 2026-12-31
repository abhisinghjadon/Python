'''126. Demonstrate the difference between a list comprehension and a generator expression using memory profile checks.'''

import sys

n=1_000_000
num_list=[i*i for i in range(n)]
num_gen=(i*i for i in range(n))

print("List Size :",sys.getsizeof(num_list)," Bytes")
print("Generator Size :",sys.getsizeof(num_gen)," Bytes")