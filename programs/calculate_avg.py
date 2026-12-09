#Function to calculate average of numbers
n = int(input("Enter the number of elements in the list: "))
def calculate_average(numbers):
    sum = 0
    for i in numbers:
        sum+=i
    avg = sum/n
    return avg

l = []
for i in range(n):
    num = int(input("Enter number to be inserted: "))
    l.append(num)
print("List:",l)
average = calculate_average(l)
print("Average =",average)