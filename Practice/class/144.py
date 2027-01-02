'''144. Implement operator overloading: override __add__ to add two Coordinate objects.'''

class Coordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Coordinate):
            return NotImplemented
        return Coordinate(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

c1 = Coordinate(7, 10)
c2 = Coordinate(17, 11)

c3 = c1 + c2
print(c3)