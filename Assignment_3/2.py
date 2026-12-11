'''Given a list of integers compute the average of all numbers in the list.'''
list=[1,2,3,4,5,6]
sum=0
for var in list :
    sum+=var

print(f"Average of givin list is {sum/len(list)}")    