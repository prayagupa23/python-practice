#Basics of python
name = "Prayag"
age = 18
gpa = 9.8
is_student = True

print(f"Name: {name}")
print(f"Age: {age}")
print(f"GPA: {gpa}")
print(f"Is Student? : {is_student}")

print("\nTypes of variables mentioned above:")
print(type(name))
print(type(age))
print(type(gpa))
print(type(is_student))

print("\nUser Input: ")
a = int(input("What are your marks in maths? : "))
print(f"Marks in Maths are: {a}")

print("\nAdding two numbers:")
num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
print("Arithmetic Operations: \n")
print("Addition: ", num1+num2)
print("Subtraction: ", num1-num2)
print("Multiplication: ",num1 * num2)
print("Division: ", num1/num2 if (num2 != 0) else "Division cannot be performed")
print("Modulus: ", num1%num2)
print("Floor Division: ", num1//num2)
print("Exponential: ", num1**num2)

print("\nSwapping num1 and num2")
x , y = num1, num2
x, y = y, x
print("Number 1: ",x)
print(f"Number 2: {y}")