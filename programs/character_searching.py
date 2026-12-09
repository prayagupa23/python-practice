s = input("Enter a sentence: ")
char = input("Enter a character: ")
if len(char) > 1:
    print("Invalid character")
else:
    count = s.count(char)
    occ = s.find(char)
    if occ <= 0:
        print("The character appears 0 times in the sentence.")
    else:
        print(f"The character appears {count} times in the sentence.")
        print(f"The first position where the character occurs: {occ}")