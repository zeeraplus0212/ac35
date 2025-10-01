import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius

# Example usage
r = float(input("Enter the radius of the circle: "))
circle = Circle(r)

print(f"Area of the circle: {round(circle.area(), 2)}")
print(f"Perimeter of the circle: {round(circle.perimeter(), 2)}")
