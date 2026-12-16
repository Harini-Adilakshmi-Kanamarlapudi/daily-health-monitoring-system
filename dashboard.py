
import tkinter as tk
from tkinter import messagebox

from health_records import open_health_records as show_health_records
from history import open_history as show_history
from bmi import open_bmi
from reports import open_reports


def create_dashboard(user_name, user_id):
    root = tk.Tk()
    root.title("Daily Health Monitoring System")
    root.geometry("850x600")
    root.configure(bg="#f0f4f8")

    heading = tk.Label(
        root,
        text="DAILY HEALTH MONITORING SYSTEM",
        font=("Arial", 22, "bold"),
        bg="#f0f4f8",
        fg="#123456"
    )
    heading.pack(pady=25)

    welcome = tk.Label(
        root,
        text=f"Welcome, {user_name}!",
        font=("Arial", 17, "bold"),
        bg="#f0f4f8",
        fg="#17B767"
    )
    welcome.pack(pady=10)

    def open_records():
        show_health_records(user_id)

    def view_history():
        show_history(user_id)

    def calculate_bmi():
        open_bmi(user_id)

    def view_reports():
        open_reports(user_id)

    def logout():
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            root.destroy()

    buttons = [
        ("Add Health Record", open_records),
        ("BMI Calculator", calculate_bmi),
        ("View Health History", view_history),
        ("Health Reports", view_reports),
        ("Logout", logout)
    ]

    for button_text, function in buttons:
        tk.Button(
            root,
            text=button_text,
            font=("Arial", 14, "bold"),
            width=28,
            height=2,
            bg="#2196F3",
            fg="white",
            activebackground="#1976D2",
            command=function
        ).pack(pady=10)

    footer = tk.Label(
        root,
        text="Daily Health Monitoring System | Python Project",
        font=("Arial", 9),
        bg="#f0f4f8",
        fg="gray"
    )
    footer.pack(side="bottom", pady=15)

    root.mainloop()


if __name__ == "__main__":
    create_dashboard("Test User", 1)
