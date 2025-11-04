from tkinter import *

window=Tk()
window.title("Event Handler")
window.geometry("100x100")

def handle_keypress(event):
    print(f"Key pressed: {event.char}")
window.bind("<Key>", handle_keypress)

def handle_click(event):
    print("The Button Clicked")
    
btn=Button(window, text="Click Me")
btn.pack()
btn.bind("<Button-1>", handle_click)
window.mainloop()