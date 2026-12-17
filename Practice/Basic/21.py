'''21. Determine if a triangle is equilateral, isosceles, or scalene based on the lengths of its
three sides.'''

s1=int(input("Enter First Side of Triangle: "))
s2=int(input("Enter Second Side of Triangle: "))
s3=int(input("Enter Third Side of Triangle: "))

if s1==s2==s3:
    print("Triangle is Equilateral")
elif s1==s2 or s2==s3 or s3==s1 :
    print("Triangle is Isosceles")
else:
    print("Triangle is Scalene")
