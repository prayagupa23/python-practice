class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def show_role(self):
        print("Role : Manager")

class Developer(Employee):
    def show_role(self):
        print("Role : Developer")

m1 = Manager("Prayag",50000)
m1.show_role()
d1 = Developer("Samir",10000)
d1.show_role()
