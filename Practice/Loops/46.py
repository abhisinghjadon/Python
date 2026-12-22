'''46. Print Pascal's Triangle up to rows using nested loops.'''

#      1
#     1 1
#    1 2 1
#   1 3 3 1
#  1 4 6 4 1
# 1 5 10 10 5 1


'''
Logic of Program

i) Row => i=0 per 1,or i=1 per 1 1
ii)Beech ke numbers (Formula):val = val * (row - col) // (col + 1)
iii)space align: total - current 
'''

n=int(input("Enter the Number of Rows : "))

for row in range(0,n):

    for space in range(n-row,0,-1):
        print("",end=" ")

    val=1
 
    for col in range(0,row+1):
        print(val,end=" ")
        val = val * (row - col) // (col + 1)
        col+=1

    print("\n",end="")