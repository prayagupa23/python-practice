#class and object
class student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def display(self):
        print("Name:",self.name)
        print("Marks:",self.marks)

s1 = student("Prayag",89)
s2 = student("Samir",90)
print("Student 1 Details:")
s1.display()
print("Student 2 Details:")
s2.display()