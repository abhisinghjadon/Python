'''120. Write a decorator that caches function results (memoization) to optimize recursive
calls.'''

'''My Code '''
# def memorize(fun):
#     memorize_dict={}

#     def warper(*agrs):
#         if agrs in memorize_dict:
#              return memorize_dict[agrs]
#         else:
#             result=fun(*agrs)
#             memorize_dict.setdefault(agrs,result)
#             return result
#     return warper

# @memorize
# def fibo(n):
#     if n<=1:
#         return n
#     return fibo(n-1)+fibo(n-2)

# print(fibo(10))

'''clean code with ai'''

from functools import wraps
def memoize(func):
    cache={}

    @wraps(func)
    def wrapper(*agrs):
        if agrs in cache:
            return cache[agrs]
        result=func(*agrs)
        cache[agrs]=result
        return result
    return wrapper

@memoize
def fibo(n):
    if n<=1:
        return n
    return fibo(n-1)+fibo(n-2)

print(f"Fibonacci series 10th terms is {fibo(10)}")