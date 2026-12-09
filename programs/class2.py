#Class 2 Program
class Rectangle:
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    def calculate_area(self):
        return self.length * self.breadth
    def calculate_perimeter(self):
        return 2 * (self.length + self.breadth)

l = int(input("Enter length of rectangle: "))
b = int(input("Enter breadth of rectangle: "))
if l<0 and b<0:
    print("Length and Breadth cannot be negative")
else:
    r1 = Rectangle(l,b)
    area = r1.calculate_area()
    perimeter = r1.calculate_perimeter()
    print("Area of rectangle:",area)
    print("Perimeter of rectangle:",perimeter)