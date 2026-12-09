#Basic Arithmetic Calculator
num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))
print("\n-----CALCULATOR-----")
print("1.Add\n2.Subtract\n3.Multiply\n4.Divide\n5.Modulus\n")
choice = int(input("Enter operation to perform: "))
if choice == 1:
    print("Sum of num1 + num2 = ",num1+num2)
elif choice == 2:
    print("Difference of num1 - num2 = ",num1-num2)
elif choice == 3:
    print("Product of num1 x num2 = ",num1*num2)
elif choice == 4:
    if num2 != 0:
        print("Division of num1 / num2 = ",num1/num2)
    else:
        print("Error : Division by zero")
elif choice == 5:
    print("Modulus of num1 % num2 = ",num1+num2)
else:
    print("Enter a valid choice!")