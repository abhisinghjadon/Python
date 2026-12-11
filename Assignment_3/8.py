''' Write a program to check whether two lists share no common elements.'''
# share no common elements list1 = [1, 2, 3, 4] list2 = [5, 6, 7, 8]
# share common elements list1 = [1, 2, 3] list2 = [3, 4]

def no_common(list1,list2):
    for item in list1:
        if item in list2:
                return False
    
    return True

list1=[1,2,13,14,11,120]
list2=[3,4,5,6,12]

print(no_common(list1,list2))

