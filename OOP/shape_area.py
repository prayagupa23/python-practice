class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    def area(self,length,breadth):
        print("Area of rectangle: ", self.length * self.breadth)
class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius
    def area(self, radius):
        print("Area of circle: ", 3.14 * radius**2)

print("\n1.Area of Rectangle\n2.Area of Circle\n")
n = int(input("Enter a choice: "))
if n == 1:
    l = int(input("Enter length of rectangle: "))
    b = int(input("Enter breadth of rectangle: "))
    r1 = Rectangle(l,b)
    r1.area(l,b)
elif n == 2:
    r = int(input("Enter radius of circle: "))
    c1 = Circle(r)
    c1.area(r)