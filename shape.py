
import math

class shape:

    def calculate_area(self):
        pass
    def calculate_peri(self):
        pass

class circle(shape):
    def __init__(self, r):
        self.r = r

    def calculate_area(self):
        return math.pi * r * r

    def calculate_perimeter(self):
        return 2 * math.pi * r
    
r = 4
c1 = circle(r)
print("Area of Circle:", c1.calculate_area())
print("Perimeter of Circle:", c1.calculate_perimeter())
print("Radius:", c1.r)
