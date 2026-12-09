#Lambda function program 4
from functools import reduce
l = []
n = int(input("Enter the number of elements in the list: "))
if n<=0:
    print("Invalid Input")
else:
    for i in range(n):
        num = int(input("Enter a number: "))
        l.append(num)
    print("List:",l)
    max = reduce(lambda a,b: a if a>b else b,l)
    print("Maximum number in the list:",max)