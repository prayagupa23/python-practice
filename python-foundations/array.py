#1D array and 2D array in python
arr = []
for i in range(5):
    num = int(input("Enter number for 1D array: "))
    arr.append(num)

print("1D Array:",arr)
print("Traversing the 1D Array:")
for num in arr:
    print(num)

matrix = []
for i in range(3):
    row = []
    for j in range(3):
        num = int(input("Enter number for 2D array: "))
        row.append(num)
    matrix.append(row)

print("2D Array:")
for row in matrix:
    print(row)