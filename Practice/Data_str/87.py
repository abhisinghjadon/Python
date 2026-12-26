'''87. Perform matrix multiplication on two compatible lists of lists'''

list1 = [[1, 2], [3, 4]]
list2 = [[1, 2], [3, 4]]

ans = [[0 for _ in range(len(list2[0]))] for _ in range(len(list1))]

for i in range(len(list1)):          # select row from list1
    for j in range(len(list2[0])):   # select col from list2
        for k in range(len(list2)):  # multiply and sum
            ans[i][j] += list1[i][k] * list2[k][j]

print(ans)