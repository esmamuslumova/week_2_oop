class SHAPE:
    def __init__(self, name):
        self.name = name
    def calculate_area(self):
        return 0
class RECTANGLE(SHAPE):
    def __init__(self, name, width, height):
        super().__init__(name)
        self.width = width
        self.height = height
    def calculate_area(self):
        return self.width * self.height
class CIRCLE(SHAPE):
    def __init__(self, name, radius):
        super().__init__(name)
        self.radius = radius
    def calculate_area(self):
        return 3.14 * (self.radius ** 2)
class TRIANGLE(SHAPE):
    def __init__(self, name, base, height):
        super().__init__(name)
        self.base = base
        self.height = height
    def calculate_area(self):
        return 0.5 * self.base * self.height
class SQUARE(SHAPE):
    def __init__(self, name, side_length):
        super().__init__(name)
        self.side_length = side_length
    def calculate_area(self):
        return self.side_length ** 2

print("Area of Rectangle:", RECTANGLE("Rectangle", 5, 10).calculate_area())
print("Area of Circle:", CIRCLE("Circle", 7).calculate_area())
print("Area of Triangle:", TRIANGLE("Triangle", 4, 8).calculate_area())
print("Area of Square:", SQUARE("Square", 6).calculate_area())