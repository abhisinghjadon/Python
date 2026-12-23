'''Check whether a given integer is a Happy Number.'''
def square(num):
    sum = 0
    temp = num
    while temp > 0:
        d = temp % 10
        sum = sum + (d ** 2)
        temp //= 10
    return sum


n = int(input("Enter a Number for check Happy Number : "))

if n <= 0:
    print(f"{n} is not a Happy Number")
else:
    a = set()
    temp = n
    while temp not in a:
        a.add(temp)
        temp = square(temp)
        if temp == 1:
            print(f"{n} is Happy Number")
            break
    else:
        print(f"{n} is not a Happy Number")