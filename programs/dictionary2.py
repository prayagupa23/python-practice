#Student dictionary program
student = {
    "student_name" : "Prayag",
    "roll_no" : 207,
    "marks" : 93
}

#update marks
updated_marks = int(input("Enter updated marks: "))
if 0 <= updated_marks <= 100:
    student.update({"marks" : updated_marks})
    print("Student Dictionary: ",student)
else:
    print("Invalid marks")

#add new field 'grade'
updated_grade = input("Enter updated grade: ")
student.update({"grade" : updated_grade})
print("Student Dictionary:",student)

#delete roll_no
del student["roll_no"]
print("Key deleted successfully : roll_no")