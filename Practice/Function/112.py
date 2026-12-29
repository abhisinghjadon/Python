'''112. Implement a closure that remembers a scaling factor (multiplier) and scales input numbers.'''



def make_scaler(factor):

    def inner(num):
     rtn=num*factor
     return rtn
    
    return inner
double=make_scaler(2)
cal=double(10)
print(cal)