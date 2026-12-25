'''Create a tuple containing a list inside, modify the list elements, and explain why this does not raise a TypeError'''

t = ([1, 2], [3, 4], [5, 6], [7, 8])

t[1].append(10)

print(t)

# Tuple ek sealed envelope (ya lock kiya hua dabba) nahi hai jo andar ki cheezon ko freeze kar de — Tuple sirf "addresses" (references/pointers) ka ek fixed group hai.

# Jab tuple banta hai, toh woh list ka data directly store nahi karta; woh bas memory mein rakhi us list ka address store karta hai.