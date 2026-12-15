'''Calculate compound interest compounded quarterly.
'''
p = 30000
r = 2
t = 4
n = 4  

a = p * (1 + (r / (100 * n))) ** (n * t)

print("Compound Interest:", round(a - p, 2))