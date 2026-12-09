#Student Grade Checker
score = int(input("Enter your score: "))
if score>=0 and score<=100:
    if score>=90:
        print("Grade A")
    elif score>=80 and score<=89:
        print("Grade B")
    elif score>=70 and score<=79:
        print("Grade C")
    elif score>=60 and score<=69:
        print("Grade D")
    else:
        print("Fail")
else:
    print("Invalid score")
