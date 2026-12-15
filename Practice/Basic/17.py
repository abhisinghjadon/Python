'''17. Use the bitwise NOT operator ~ on an integer and explain the two's complement
output.'''

n = 5
res = ~n

print(f"Original number : {n}  -> Binary (8-bit): {n:08b}")
print(f"Bitwise NOT (~{n}): {res} -> Two's Complement (8-bit): {res & 0xFF:08b}")


#Ai modification 
'''
res & 0xFF: Jab res = -6 ke saath & 0xFF karte hain, 
toh Python infinite leading 1s ko kaat kar sirf aakhiri ke 8 bits (250, yani 11111010) nikal leta hai. 
(Bina & 0xFF ke -6 ka binary -0000110 print hota, asli 11111010 nahi).
'''