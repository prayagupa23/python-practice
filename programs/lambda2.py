#Lambda function program 2
l = []
n = int(input("Enter number of elements in list: "))
if n <= 0:
    print("Invalid Input")
else:
    for i in range(n):
        num = int(input("Enter a number: "))
        l.append(num)
    print("Original List:",l)
    even_no = list(filter(lambda n:n%2 == 0,l))
    print("Filtered list of even numbers:",even_no)