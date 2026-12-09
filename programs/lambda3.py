#Lambda function program 3
from functools import reduce
l = []
n = int(input("Enter the number of elements in the list: "))
if n <=0:
    print("Invalid Input")
else:
    for i in range(n):
        num = int(input("Enter a number: "))
        l.append(num)
    print("List:",l)
    sum = reduce(lambda a,b: a+b, l)
    print("Sum of elements:",sum)
    