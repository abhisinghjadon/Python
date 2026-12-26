'''88. Calculate the sum of the primary diagonal elements of a square matrix.'''

matrix=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

sum=0

for i in range(len(matrix)):
    sum+=matrix[i][i]

print("Sun of Diagonal is : ",sum)