#Dictionary
dict = {}
for i in range(3):
    key = input("Enter key: ")
    value = input("Enter value: ")
    dict[key] = value

print("Keys:",dict.keys())
print("Values:",dict.values())

new_key = input("Enter new key: ")
new_val = input("Enter new value: ")
dict[new_key]=new_val
print("Newly added key's value:",dict[new_key])