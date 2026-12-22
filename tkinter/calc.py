import tkinter as tk
from tkinter import messagebox

BG = "#1E1E1E"
FG = "#D4D4D4"
ACCENT = "#0E639C"  
ACCENT_HOVER = "#1177BB"

def calc_sum():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        result = num1 + num2
        messagebox.showinfo("Result", f"The sum is: {result}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers.")

def calc_difference():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        result = num1 - num2
        messagebox.showinfo("Result", f"The difference is: {result}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers.")

def calc_product():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        result = num1 * num2
        messagebox.showinfo("Result", f"The product is: {result}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers.")

def calc_quotient():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        if num2 == 0:
            messagebox.showerror("Invalid Input", "The second number cannot be zero.")
        else:
            result = num1 / num2
            messagebox.showinfo("Result", f"The quotient is: {result}")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numbers.")

window = tk.Tk()
window.title("Simple Calculator")
window.geometry("300x200")
window.config(bg=BG)
label_num1 = tk.Label(window, text="Number 1:", bg=BG, fg=FG)
label_num1.pack()
entry_num1 = tk.Entry(window)
entry_num1.pack()

label_num2 = tk.Label(window, text="Number 2:", bg=BG, fg=FG)
label_num2.pack()
entry_num2 = tk.Entry(window)
entry_num2.pack()

button_sum = tk.Button(window, text="Calculate Sum", command=calc_sum, bg=ACCENT, fg=FG, activebackground=ACCENT_HOVER)
button_sum.pack()

button_subtract = tk.Button(window, text="Calculate Difference", command=calc_difference, bg=ACCENT, fg=FG, activebackground=ACCENT_HOVER)
button_subtract.pack()

button_multiply = tk.Button(window, text="Calculate Product", command=calc_product, bg=ACCENT, fg=FG, activebackground=ACCENT_HOVER)
button_multiply.pack()

button_divide = tk.Button(window, text="Calculate Quotient", command=calc_quotient, bg=ACCENT, fg=FG, activebackground=ACCENT_HOVER)
button_divide.pack()

window.mainloop()