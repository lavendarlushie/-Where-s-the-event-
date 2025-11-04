from tkinter import *
from tkinter import messagebox

window=Tk()
window.title("Virus Alert System")
window.geometry("300x300")

def Message():
    messagebox.showwarning("Virus Alert", "Virus Detected!")

btn=Button(window, text="Scan for Virus", command=Message)
btn.place(x=80, y=80)

window.mainloop()