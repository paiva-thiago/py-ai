import tkinter as tk
from tkinter import messagebox

def on_button_click():
    label.config(text="Button Clicked!")

def salute():
    name = entry.get().strip()
    if name:
        messagebox.showinfo("Hello", f"Hello, {name}!")
    else:
        messagebox.showwarning("Oops", "Please enter your name first.")

window = tk.Tk()
window.title("Hello Tkinter")
window.geometry("300x200")

label = tk.Label(window, text="Hello!", 
                         font=("Arial", 24),
                         fg="white",
                         bg="gray")
label.pack()

entry = tk.Entry(window)
entry.pack()

button_salute = tk.Button(window, text="Salute", command=salute)
button_salute.pack()

button = tk.Button(window, text="Click Here!", command=on_button_click)
button.pack()

window.mainloop()