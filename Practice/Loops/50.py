'''50. Generate all prime factors of an integer using a loop'''
n = int(input("Enter a Number for find Prime factors : "))
print(f"Prime Factors of {n} :", end=" ")

if n < 2:
    print("None (must be >= 2)")
else:
    temp = n
    i = 2
    while i * i <= temp:
        while temp % i == 0:
            print(i, end=" ")
            temp //= i
        i += 1
    if temp > 1:
        print(temp, end=" ")