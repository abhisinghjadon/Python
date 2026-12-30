'''124. Generate an infinite stream of Fibonacci numbers using yield'''
def infi_fibo():
    a,b=0,1
    while True:
        yield a
        a,b=b,a+b

gen=infi_fibo()

for i in range(10):
    print(next(gen),end=", ")