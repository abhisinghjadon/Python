'''66. Transpose a matrix represented as a list of lists using a nested list comprehension.'''
matrix=[[1,2,3],[4,5,6]]

trans=[[row[col] for row in matrix] for col in range(len(matrix[0]))]

print("Transpose Matrix :")
print(trans)