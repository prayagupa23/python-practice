#2D Array Program
matrix = []
for i in range(3):
    row = []
    for j in range(3):
        num = int(input("Enter number of 2D array: "))
        row.append(num)
    matrix.append(row)

print("\nThe 3x3 matrix:")
for i in range(3):
    for j in range(3):
        print(matrix[i][j],end=" ")
    print()

print("\nRow Totals:")
for i in range(3):
    sum = 0
    for j in range(3):
        sum += matrix[i][j]
    print(f"Sum of row {i}:",sum)
print("\nColumn Totals:")
for j in range(3):
    sum = 0
    for i in range(3):
        sum += matrix[i][j]
    print(f"Sum of column {j}:",sum)