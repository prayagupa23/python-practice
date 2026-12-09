#List
list = []
for i in range(5):
    num = int(input("Enter a number: "))
    list.append(num)

#display list
print("List: ",list)

#add new number to the list
new_num = int(input("Enter new number to be added: "))
list.append(new_num)
print(new_num,"is added to the list")

#sort the list in ascending order
list.sort()
print("Sorted List(ascending order): ",list)

#remove a number entered by the user
remove_num = int(input("Enter number to be removed: "))
list.remove(remove_num)

#final list
print("Final List: ",list)