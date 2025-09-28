from tkinter import *
from datetime import datetime

root = Tk()
root.title("Age Calculator")
root.geometry("500x500")
#now = datetime.now()

label_1 = Label(root,text = "Enter you birth date here: ")
label_1.pack(pady=10)
e1 = Entry(root)
e1.pack(pady=10)



def calculate():
    try:
        c = int(e1.get())
        if c < 0:
            raise ValueError
        year = datetime.now().year
        d = year - c
        result.config(text = f"You are {d} years old.")
    except ValueError:
        result.config(text = "Please try again.")

btn = Button(root,text="Calculate",command=calculate)
btn.pack(pady=10)

result = Label(root,text="")
result.pack(pady=5)

root.mainloop()