#Tuple
list = []
for i in range(5):
    num = int(input("Enter a number: "))
    list.append(num)

t = tuple(list)

#display
print("Tuple: ",t)

max_val = max(t)
min_val = min(t)

print("Maximum Value:",max_val)
print("Minimum Value:",min_val)

sum_t = sum(t)
print("Sum of all elements:",sum_t)

print("2nd Element of tuple:",t[1])
print("4th Element of tuple:",t[3])
