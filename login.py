
import tkinter as tk
from tkinter import messagebox
import sqlite3

from dashboard import create_dashboard
from security import hash_password, verify_password


def connect_db():
    return sqlite3.connect("health.db")


def register():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get()

    if not name or not email or not password:
        messagebox.showerror("Error", "Please fill all fields")
        return

    if len(password) < 6:
        messagebox.showerror("Error", "Password must contain 6 characters")
        return

    conn = connect_db()
    try:
        conn.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, hash_password(password))
        )
        conn.commit()
        messagebox.showinfo("Success", "Registration successful!")
        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Email already registered")
    finally:
        conn.close()


def login():
    email = email_entry.get().strip()
    password = password_entry.get()

    if not email or not password:
        messagebox.showerror("Error", "Enter email and password")
        return

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, name, password FROM users WHERE email = ?",
        (email,)
    )
    user = cursor.fetchone()
    conn.close()

    if user and verify_password(password, user[2]):
        messagebox.showinfo("Success", "Login successful!")
        root.destroy()
        create_dashboard(user[1], user[0])
    else:
        messagebox.showerror("Login Failed", "Invalid email or password")


root = tk.Tk()
root.title("Daily Health Monitoring System")
root.geometry("400x450")
root.configure(bg="#f0f4f8")

tk.Label(root, text="DAILY HEALTH MONITORING SYSTEM",
         font=("Arial", 16, "bold"),
         bg="#f0f4f8", fg="#123456").pack(pady=25)

tk.Label(root, text="Name", bg="#f0f4f8",
         font=("Arial", 12)).pack()

name_entry = tk.Entry(root, font=("Arial", 12), width=30)
name_entry.pack(pady=5)

tk.Label(root, text="Email", bg="#f0f4f8",
         font=("Arial", 12)).pack()

email_entry = tk.Entry(root, font=("Arial", 12), width=30)
email_entry.pack(pady=5)

tk.Label(root, text="Password", bg="#f0f4f8",
         font=("Arial", 12)).pack()

password_entry = tk.Entry(root, font=("Arial", 12),
                          width=30, show="*")
password_entry.pack(pady=5)

tk.Button(root, text="Register", command=register,
          font=("Arial", 12, "bold"),
          bg="#4CAF50", fg="white",
          width=20).pack(pady=15)

tk.Button(root, text="Login", command=login,
          font=("Arial", 12, "bold"),
          bg="#2196F3", fg="white",
          width=20).pack(pady=5)

root.mainloop()
