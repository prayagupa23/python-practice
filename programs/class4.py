class Employee:
    def __init__(self,name,employee_id,salary):
        self.name=name
        self.employee_id=employee_id
        self.salary=salary
    def show_details(self):
        print("Employee Name:",self.name)
        print("Employee ID:",self.employee_id)
        print("Salary:",self.salary)
    def increment_salary(self,percentage):
        self.salary = self.salary + self.salary*percentage / 100
        return self.salary

e1 = Employee("Prayag",101,50000)
e2 = Employee("Samir",102,10000)
print("Employee 1 details:")
e1.show_details()
print("Salary after applying an increment of 10%:",e1.increment_salary(10))
print("\nEmployee 2 details:")
e2.show_details()
print("Salary after applying an increment of 20%:",e2.increment_salary(20))
