import tkinter as tk
from tkinter import messagebox

def calculate_bmi():
    try:
        height = float(height_entry.get())
        weight = float(weight_entry.get())

        if height <= 0 or weight <= 0:
            raise ValueError

        bmi = weight / ((height / 100) ** 2)

        
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 24.9:
            category = "Normal"
        elif 24.9 <= bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"

        result_label.config(text=f"BMI: {bmi:.2f}\nCategory: {category}", fg="white")

    except:
        messagebox.showerror("Invalid Input", "Please enter valid height & weight values.")

root = tk.Tk()
root.title("BMI Calculator")
root.geometry("380x450")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

display_frame = tk.Frame(root, bg="#1e1e1e")
display_frame.pack(pady=20)

title_label = tk.Label(display_frame, text="BMI Calculator", font=("Arial", 20, "bold"), bg="#1e1e1e", fg="white")
title_label.pack()


input_frame = tk.Frame(root, bg="#1e1e1e")
input_frame.pack(pady=10)


tk.Label(input_frame, text="Height (cm):", font=("Arial", 13), bg="#1e1e1e", fg="white").grid(row=0, column=0, pady=10)
height_entry = tk.Entry(input_frame, font=("Arial", 14), width=10, justify="center")
height_entry.grid(row=0, column=1, padx=10)


tk.Label(input_frame, text="Weight (kg):", font=("Arial", 13), bg="#1e1e1e", fg="white").grid(row=1, column=0, pady=10)
weight_entry = tk.Entry(input_frame, font=("Arial", 14), width=10, justify="center")
weight_entry.grid(row=1, column=1, padx=10)


calc_button = tk.Button(root, text="Calculate BMI", font=("Arial", 16, "bold"),
                        bg="green", fg="white", width=15, height=1, command=calculate_bmi)
calc_button.pack(pady=20)


result_label = tk.Label(root, text="", font=("Arial", 16), bg="#1e1e1e", fg="white")
result_label.pack(pady=10)


root.mainloop()
