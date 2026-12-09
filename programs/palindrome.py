#Palindrome Checker
s = input("Enter a string: ")
s = s.lower()
if s[::-1] == s:
    print(f"\"{s}\" is a palindrome string.")
else:
    print(f"\"{s}\" is not a palindrome string.")