
import tkinter as tk
from tkinter import messagebox
import sqlite3
from datetime import date


def save_record(user_id):

    record_date = date_entry.get()
    weight = weight_entry.get()
    height = height_entry.get()
    heart_rate = heart_entry.get()
    systolic = systolic_entry.get()
    diastolic = diastolic_entry.get()
    water = water_entry.get()
    temperature = temperature_entry.get()

    # Check empty fields
    if not all([record_date, weight, height, heart_rate,
                systolic, diastolic, water, temperature]):
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        weight = float(weight)
        height = float(height)
        heart_rate = int(heart_rate)
        systolic = int(systolic)
        diastolic = int(diastolic)
        water = float(water)
        temperature = float(temperature)

        if weight <= 0 or height <= 0 or heart_rate <= 0:
            raise ValueError

        if systolic <= 0 or diastolic <= 0 or water < 0:
            raise ValueError

        if temperature <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Error", "Enter valid positive numeric values"
        )
        return

    # Calculate BMI
    height_m = height / 100
    bmi = weight / (height_m * height_m)

    # Save into database
    conn = sqlite3.connect("health.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO health_records
        (user_id, record_date, weight, height, bmi,
         heart_rate, systolic, diastolic, water_intake, temperature)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id, record_date, weight, height, bmi,
        heart_rate, systolic, diastolic, water, temperature
    ))

    conn.commit()
    conn.close()

    messagebox.showinfo(
        "Success",
        f"Health record saved!\nYour BMI is {bmi:.2f}"
    )

    clear_fields()


def clear_fields():

    for entry in entries:
        entry.delete(0, tk.END)


def open_health_records(user_id):

    global record_window
    global date_entry, weight_entry, height_entry
    global heart_entry, systolic_entry, diastolic_entry
    global water_entry, temperature_entry, entries

    record_window = tk.Toplevel()
    record_window.title("Daily Health Records")
    record_window.geometry("450x650")
    record_window.configure(bg="#f0f4f8")

    tk.Label(
        record_window,
        text="Daily Health Records",
        font=("Arial", 18, "bold"),
        bg="#f0f4f8"
    ).pack(pady=15)

    fields = [
        ("Date (YYYY-MM-DD)", date.today().isoformat()),
        ("Weight (kg)", ""),
        ("Height (cm)", ""),
        ("Heart Rate (BPM)", ""),
        ("Systolic BP", ""),
        ("Diastolic BP", ""),
        ("Water Intake (Litres)", ""),
        ("Temperature (°C)", "")
    ]

    entries = []

    for label_text, default_value in fields:

        tk.Label(
            record_window,
            text=label_text,
            bg="#f0f4f8"
        ).pack()

        entry = tk.Entry(record_window, width=30)
        entry.pack(pady=5)

        entry.insert(0, default_value)
        entries.append(entry)

    (date_entry, weight_entry, height_entry, heart_entry,
     systolic_entry, diastolic_entry, water_entry,
     temperature_entry) = entries

    tk.Button(
        record_window,
        text="Save Health Record",
        command=lambda: save_record(user_id),
        width=25,
        bg="#2196F3",
        fg="white"
    ).pack(pady=15)

    tk.Button(
        record_window,
        text="Clear Fields",
        command=clear_fields,
        width=25
    ).pack()


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    open_health_records(1)
    root.mainloop()
