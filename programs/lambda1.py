#lambda functions program 1
l = []
n = int(input("Enter the number of elements in list: "))
if n<=0:
    print("Invalid Input")
else:
    for i in range(n):
        num = int(input("Enter the number: "))
        l.append(num)

    print("Original List: ",l)

    #Squares of numbers = num*num
    square_num = list(map(lambda n: n*n,l))
    print("Squared List: ",square_num)