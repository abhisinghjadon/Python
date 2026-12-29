'''111. Combine map() and filter() to double only the even numbers in a list.'''

def combine(list_data):
    double=list(map(lambda x:x*2,filter(lambda y : y%2==0,list_data)))
    return double

print(combine([12,7,4,8,4,5,1,5,11,6,71,8]))