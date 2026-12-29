'''113. Create a closure that tracks state (e.g., a simple counter that increments on every call).'''

def inti():
    counter=0
    def call():
        nonlocal counter
        counter+=1
        if counter>0:return counter 
    return call


check=inti()

check()
check()
check()
check()
print(check())