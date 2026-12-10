from tkinter import *

def add():
    try:
        num1 = int(e1.get())
        num2 = int(e2.get())
        result.config(text="Sum:"+str(num1+num2))
    except ValueError:
        result.config(text="Enter valid numbers!")

root = Tk()
root.title("Basic Calculator")
root.geometry("300x200")

Label(root,text="Enter first number:").pack()
e1 = Entry(root)
e1.pack()

Label(root,text="Enter second number:").pack()
e2 = Entry(root)
e2.pack()

Button(root,text="Add",command=add).pack()

result = Label(root,text="Result:")
result.pack()

root.mainloop()