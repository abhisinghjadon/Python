'''147. Override __str__ and __repr__ and explain the difference between them'''
class Book:
    def __init__(self,title,price):
        self.title=title
        self.price=price

    def __str__(self):
            return f"{self.title} - ₹{self.price}"

    def __repr__(self):
           return f"{self.__class__.__name__}('{self.title}', {self.price})"

b=Book("Python",500)

print(b)
print(repr (b))
print([(b)])

        