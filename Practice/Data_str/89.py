'''89. Check if a 2D matrix is symmetric (equal to its transpose).'''
matrix = [
    [1, 2, 3],
    [2, 5, 6],
    [3, 6, 9]
]

trans = []
for i in range(len(matrix)):
    row = []
    for j in range(len(matrix[i])):
        row.append(matrix[j][i])
    trans.append(row)


print("Original  :", matrix)
print("Transpose :", trans)

if matrix == trans:
    print("Symmetric Matrix")
else:
    print("Not a Symmetric Matrix")