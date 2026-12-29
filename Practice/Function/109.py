'''109. Filter out all odd numbers from a list using filter() and a lambda function.'''

num=[4,74,85,94,24,87,26,51,540,11,12,45,74,64,52,32,41,74,856,85]

fil=list(filter(lambda x: x%2==0,num))

print(fil)