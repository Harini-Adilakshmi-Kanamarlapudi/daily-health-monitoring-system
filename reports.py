
import tkinter as tk
import sqlite3
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def open_reports(user_id):

    window = tk.Toplevel()
    window.title("Health Reports")
    window.geometry("850x600")
    window.configure(bg="#f0f4f8")

    tk.Label(
        window,
        text="HEALTH REPORTS",
        font=("Arial", 20, "bold"),
        bg="#f0f4f8"
    ).pack(pady=15)

    conn = sqlite3.connect("health.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT record_date, weight, bmi, heart_rate
        FROM health_records
        WHERE user_id = ?
        ORDER BY record_date, id
    """, (user_id,))

    records = cursor.fetchall()
    conn.close()

    if not records:
        messagebox.showinfo(
            "Reports",
            "No health records available!"
        )
        window.destroy()
        return

    dates = [row[0] for row in records]
    weights = [row[1] for row in records]
    bmi_values = [row[2] for row in records]
    heart_rates = [row[3] for row in records]

    # Display summary
    summary = (
        f"Total Records: {len(records)}\n"
        f"Latest Weight: {weights[-1]} kg\n"
        f"Latest BMI: {bmi_values[-1]:.2f}\n"
        f"Latest Heart Rate: {heart_rates[-1]} BPM"
    )

    tk.Label(
        window,
        text=summary,
        font=("Arial", 12, "bold"),
        bg="#f0f4f8",
        justify="left"
    ).pack(pady=10)

    # Create weight graph
    figure = Figure(figsize=(8, 4), dpi=100)
    chart = figure.add_subplot(111)

    chart.plot(
        dates,
        weights,
        marker="o",
        label="Weight (kg)"
    )

    chart.set_title("Weight Progress")
    chart.set_xlabel("Date")
    chart.set_ylabel("Weight (kg)")
    chart.legend()
    chart.grid(True)

    figure.tight_layout()

    canvas = FigureCanvasTkAgg(figure, master=window)
    canvas.draw()
    canvas.get_tk_widget().pack(
        fill="both",
        expand=True,
        padx=15,
        pady=10
    )
