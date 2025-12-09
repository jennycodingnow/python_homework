#Task 5
import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def __str__(self):
        return f"Point({self.x}, {self.y})"
    
    def euclidean_distance(self, other):
        #euclidean distance formula found by chatGPT
        return math.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)
    


class Vector(Point):
    def __init__(self,x,y):
        super().__init__(x,y)

    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)


p1 = Point(5,2)
p2 = Point(1,3)

print("Point p1:", p1)
print("Point p2:", p2)
print("Equality:", p1 == p2)
print("Distance:", p1.euclidean_distance(p2))


v1 = Vector(6, 8)
v2 = Vector(2, 9)

print("\nVector v1:", v1)
print("Vector v2:", v2)

v3 = v1 + v2
print("v1 + v2 =", v3)

    
