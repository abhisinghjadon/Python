''' Input two lists of integers from the user. Merge them into one list and sort the result.
    list1 = [1, 2, 7] , list2 = [2, 4, 5] result =[1, 2, 3, 4, 5, 7]
'''

def input_data(list,name):
    list=list()
    while True:
        var=(input(f"Enter the member for {name} list or Enter com if list Complete :"))
        if(var.lower()=='com'):
         print()
         return list
        else :
           list.append(int(var))

first=input_data(list,"1st")
second=input_data(list,"2nd")

result=(first + second)
result.sort()
print(result)