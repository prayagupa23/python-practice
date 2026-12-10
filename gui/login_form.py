from tkinter import *
from tkinter import messagebox

def login():
    username = e1.get()
    password = e2.get()
    if username == "" and password == "":
        messagebox.showerror("Error","Fill all fields")
    else:
        messagebox.showinfo("Login","Login successful")

root = Tk()
root.title("Login Form")
root.geometry("300x200")

Label(root,text="Enter username:").pack()
e1 = Entry(root)
e1.pack()

Label(root,text="Enter password:").pack()
e2 = Entry(root,show="*")
e2.pack()

Button(root,text="Login",command=login).pack()

root.mainloop()