import tkinter as tk
from tkinter import messagebox
import math

def calculate():
    """Evaluate the expression entered by the user."""
    try:
        expr = entry.get()
        result = eval(expr, {"__builtins__": None}, math.__dict__)
        messagebox.showinfo("Result", f"Result: {result}")
    except Exception as e:
        messagebox.showerror("Error", f"Invalid Input: {e}")

def insert_value(val):
    entry.insert(tk.END, val)

def clear_entry():
    entry.delete(0, tk.END)

def trig_func(func):
    """Handle trigonometric calculations."""
    try:
        angle = float(entry.get())
        rad = math.radians(angle)
        if func == 'sin':
            result = math.sin(rad)
        elif func == 'cos':
            result = math.cos(rad)
        elif func == 'tan':
            result = math.tan(rad)
        elif func == 'asin':
            result = math.degrees(math.asin(angle))
        elif func == 'acos':
            result = math.degrees(math.acos(angle))
        elif func == 'atan':
            result = math.degrees(math.atan(angle))
        messagebox.showinfo(func.upper(), f"{func}({angle}) = {result:.5f}")
    except Exception as e:
        messagebox.showerror("Error", f"Invalid Input: {e}")

def factorial():
    try:
        num = int(entry.get())
        result = math.factorial(num)
        messagebox.showinfo("Factorial", f"{num}! = {result}")
    except Exception as e:
        messagebox.showerror("Error", f"Invalid Input: {e}")

def sqrt():
    try:
        num = float(entry.get())
        result = math.sqrt(num)
        messagebox.showinfo("Square Root", f"√{num} = {result}")
    except Exception as e:
        messagebox.showerror("Error", f"Invalid Input: {e}")

# GUI setup
root = tk.Tk()
root.title("Advanced Trigonometric Calculator")
root.geometry("400x600")
root.config(bg="#202124")

entry = tk.Entry(root, width=25, font=('Arial', 18), justify='right', bg="#f8f9fa")
entry.pack(pady=20)

# Basic buttons
buttons = [
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','+','^'
]

frame = tk.Frame(root, bg="#202124")
frame.pack()

row, col = 0, 0
for b in buttons:
    tk.Button(frame, text=b, width=5, height=2, font=('Arial', 14),
              bg="#5f6368", fg="white", command=lambda x=b: insert_value(x)).grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col > 3:
        col = 0
        row += 1

# Special buttons
tk.Button(root, text="=", width=10, height=2, bg="green", fg="white", font=('Arial', 14), command=calculate).pack(pady=5)
tk.Button(root, text="Clear", width=10, height=2, bg="red", fg="white", font=('Arial', 14), command=clear_entry).pack(pady=5)
tk.Button(root, text="√", width=10, height=2, font=('Arial', 14), command=sqrt).pack(pady=5)
tk.Button(root, text="Factorial", width=10, height=2, font=('Arial', 14), command=factorial).pack(pady=5)

# Trigonometric Buttons
trig_frame = tk.Frame(root, bg="#202124")
trig_frame.pack(pady=10)

trigs = ['sin', 'cos', 'tan', 'asin', 'acos', 'atan']
for i, t in enumerate(trigs):
    tk.Button(trig_frame, text=t, width=6, height=2, font=('Arial', 12),
              bg="#4285F4", fg="white", command=lambda f=t: trig_func(f)).grid(row=i//3, column=i%3, padx=5, pady=5)

root.mainloop()


