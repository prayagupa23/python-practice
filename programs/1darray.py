#1D Array program
arr = []
for i in range(5):
    num = int(input("Enter number for 1D array: "))
    arr.append(num)
print("Array elements: ",arr)
sum=0
for i in arr:
    sum+=i
print("Sum of all elements of 1D array:",sum)
print("Maximum Element of 1D array:",max(arr))