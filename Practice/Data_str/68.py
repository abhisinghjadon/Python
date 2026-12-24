'''68. Flatten a deep nested 2D list into a 1D list using list comprehension.'''

matrix=[[1,2,3],[4,5,6]]
list=[]

for row in range(0,len(matrix)):
    for col in range(0,len(matrix[row])):
        list.append(matrix[row][col])

print(list)