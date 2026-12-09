#Fibonacci series
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1)+fibonacci(n-2)

n = int(input("Enter the range of fibonacci series: "))
if n<=0:
    print("Invalid range")
else:
    print("Fibonacci series: ")
    for i in range(n):
        print(fibonacci(i),end = " ")