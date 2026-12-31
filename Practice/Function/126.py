'''126. Demonstrate the difference between a list comprehension and a generator expression using memory profile checks.'''


# Core Concept (Difference kya hai?):
# List Comprehension [...]: Saari values ko ek saath bana kar RAM mein store kar leta hai. (Size bahut bada — MBs mein).

# Generator Expression (...): Sirf ek generator object banata hai jo values ko on-demand (yield) deta hai. (Size na ke barabar — sirf ~100–200 bytes, chahe range 10 lakh ho ya 1 crore).

import sys

n=1_000_000
num_list=[i*i for i in range(n)]
num_gen=(i*i for i in range(n))

print("List Size :",sys.getsizeof(num_list)," Bytes")
print("Generator Size :",sys.getsizeof(num_gen)," Bytes")