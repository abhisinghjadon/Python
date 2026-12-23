'''Search for a target value in a sorted list using Binary Search'''

list=[1,8,6,9,1,5,7,15,5,15,2,15,84,94,45,78,15,145]

#first sort the list 
list.sort()
print(list)

n=int(input("Enter the Target Value : "))

start=0
end=len(list)-1
mid=0
print("Sort List : ",list)
while start <= end:
    mid=((start+end)//2)
   # print(len(list),mid)
    val=list[mid]
    if n==val:
        print(f"Target found at index {mid}")
        break
    elif n>val:
        start=mid
    else:
        end=mid
else:
    print('Target not Found')