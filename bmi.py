
import tkinter as tk
from tkinter import messagebox
import sqlite3

def open_bmi(user_id):
    window = tk.Toplevel()
    window.title("BMI Calculator")
    window.geometry("500x500")
    window.configure(bg="#f0f4f8")

    tk.Label(window, text="BMI CALCULATOR",
             font=("Arial", 22, "bold"), bg="#f0f4f8").pack(pady=20)

    result = tk.Label(window, text="Click to calculate BMI",
                      font=("Arial", 14), bg="#f0f4f8")
    result.pack(pady=15)

    bmi_label = tk.Label(window, text="BMI: --",
                         font=("Arial", 25, "bold"), bg="#f0f4f8")
    bmi_label.pack(pady=10)

    category_label = tk.Label(window, text="Category: --",
                              font=("Arial", 16, "bold"), bg="#f0f4f8")
    category_label.pack(pady=10)

    healthy_label = tk.Label(window, text="Healthy weight: --",
                              font=("Arial", 13), bg="#f0f4f8")
    healthy_label.pack(pady=20)

    def calculate():
        conn = sqlite3.connect("health.db")
        cursor = conn.cursor()
        cursor.execute("""
            SELECT weight, height FROM health_records
            WHERE user_id = ?
            ORDER BY record_date DESC, id DESC LIMIT 1
        """, (user_id,))
        record = cursor.fetchone()
        conn.close()

        if not record:
            messagebox.showwarning("Warning", "Add a health record first")
            return

        weight, height = record
        if weight <= 0 or height <= 0:
            messagebox.showerror("Error", "Invalid height or weight")
            return

        height_m = height / 100
        bmi = weight / (height_m ** 2)

        if bmi < 18.5:
            category, color = "Underweight", "#2196F3"
        elif bmi < 25:
            category, color = "Normal Weight", "#4CAF50"
        elif bmi < 30:
            category, color = "Overweight", "#FF9800"
        else:
            category, color = "Obesity", "#F44336"

        min_weight = 18.5 * height_m ** 2
        max_weight = 24.9 * height_m ** 2

        result.config(text=f"Weight: {weight} kg | Height: {height} cm")
        bmi_label.config(text=f"BMI: {bmi:.2f}", fg=color)
        category_label.config(text=f"Category: {category}", fg=color)
        healthy_label.config(
            text=f"Healthy weight range: {min_weight:.1f} - {max_weight:.1f} kg"
        )

    tk.Button(window, text="Calculate BMI", command=calculate,
              font=("Arial", 13, "bold"), bg="#2196F3",
              fg="white", width=20).pack(pady=20)

    tk.Label(window, text="BMI is a screening tool, not a medical diagnosis.",
             font=("Arial", 9), bg="#f0f4f8", fg="gray").pack(pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    open_bmi(1)
    root.mainloop()
