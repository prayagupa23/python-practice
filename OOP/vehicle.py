#Parent class
class Vehicle:
    def __init__(self,brand,year):
        self.brand=brand
        self.year=year
    def display_details(self):
        print("Brand:",self.brand)
        print("Year:",self.year)

#child class 1 = Car
class Car(Vehicle):
    def __init__(self,brand,year,model):
        super().__init__(brand,year)
        self.model = model
    def display_details(self):
        print("Brand:",self.brand)
        print("Year:",self.year)
        print("Model:",self.model)

#child class 2 = Bike
class Bike(Vehicle):
    def __init__(self,brand,year,type):
        super().__init__(brand,year)
        self.type = type
    def display_details(self):
        print("Brand:",self.brand)
        print("Year:",self.year)
        print("Type:",self.type)

c1 = Car("Mercedes",2008,"XY-Z")
b1 = Bike("Yamaha",2009,"Superbike")

print("Details of Car:")
c1.display_details()
print("\nDetails of Bike:")
b1.display_details()