
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import date


def open_history(user_id):

    window = tk.Toplevel()
    window.title("Health History")
    window.geometry("1100x550")
    window.configure(bg="#f0f4f8")

    tk.Label(
        window,
        text="YOUR HEALTH HISTORY",
        font=("Arial", 20, "bold"),
        bg="#f0f4f8"
    ).pack(pady=15)

    columns = (
        "ID", "Date", "Weight", "Height", "BMI",
        "Heart Rate", "BP", "Water", "Temperature"
    )

    table = ttk.Treeview(
        window,
        columns=columns,
        show="headings",
        height=12
    )

    for column in columns:
        table.heading(column, text=column)
        table.column(column, width=105, anchor="center")

    table.pack(fill="both", expand=True, padx=10, pady=10)

    def load_records():

        for item in table.get_children():
            table.delete(item)

        conn = sqlite3.connect("health.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, record_date, weight, height, bmi,
                   heart_rate, systolic, diastolic,
                   water_intake, temperature
            FROM health_records
            WHERE user_id = ?
            ORDER BY record_date DESC, id DESC
        """, (user_id,))

        records = cursor.fetchall()
        conn.close()

        for record in records:

            table.insert(
                "",
                tk.END,
                values=(
                    record[0],
                    record[1],
                    record[2],
                    record[3],
                    round(record[4], 2),
                    record[5],
                    f"{record[6]}/{record[7]}",
                    record[8],
                    record[9]
                )
            )

    def delete_record():

        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select a record to delete"
            )
            return

        values = table.item(selected[0], "values")
        record_id = values[0]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Do you want to delete this health record?"
        )

        if confirm:

            conn = sqlite3.connect("health.db")
            cursor = conn.cursor()

            cursor.execute("""
                DELETE FROM health_records
                WHERE id = ? AND user_id = ?
            """, (record_id, user_id))

            conn.commit()
            conn.close()

            load_records()

            messagebox.showinfo(
                "Success",
                "Record deleted successfully!"
            )

    def update_record():

        selected = table.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select a record to update"
            )
            return

        values = table.item(selected[0], "values")
        record_id = values[0]

        conn = sqlite3.connect("health.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT record_date, weight, height, heart_rate,
                   systolic, diastolic, water_intake, temperature
            FROM health_records
            WHERE id = ? AND user_id = ?
        """, (record_id, user_id))

        record = cursor.fetchone()
        conn.close()

        if not record:
            messagebox.showerror("Error", "Record not found")
            return

        edit_window = tk.Toplevel(window)
        edit_window.title("Update Health Record")
        edit_window.geometry("400x600")

        labels = [
            "Date (YYYY-MM-DD)",
            "Weight (kg)",
            "Height (cm)",
            "Heart Rate",
            "Systolic BP",
            "Diastolic BP",
            "Water Intake (Litres)",
            "Temperature (°C)"
        ]

        entries = []

        for label, value in zip(labels, record):

            tk.Label(edit_window, text=label).pack(pady=3)

            entry = tk.Entry(edit_window, width=30)
            entry.pack(pady=3)
            entry.insert(0, str(value))

            entries.append(entry)

        def save_update():

            try:
                new_date = entries[0].get().strip()
                date.fromisoformat(new_date)

                weight = float(entries[1].get())
                height = float(entries[2].get())
                heart = int(entries[3].get())
                systolic = int(entries[4].get())
                diastolic = int(entries[5].get())
                water = float(entries[6].get())
                temperature = float(entries[7].get())

                if (weight <= 0 or height <= 0 or heart <= 0
                        or systolic <= 0 or diastolic <= 0
                        or water < 0 or temperature <= 0):
                    raise ValueError

                bmi = weight / ((height / 100) ** 2)

                conn = sqlite3.connect("health.db")
                cursor = conn.cursor()

                cursor.execute("""
                    UPDATE health_records
                    SET record_date=?, weight=?, height=?, bmi=?,
                        heart_rate=?, systolic=?, diastolic=?,
                        water_intake=?, temperature=?
                    WHERE id=? AND user_id=?
                """, (
                    new_date, weight, height, bmi,
                    heart, systolic, diastolic,
                    water, temperature,
                    record_id, user_id
                ))

                conn.commit()
                conn.close()

                edit_window.destroy()
                load_records()

                messagebox.showinfo(
                    "Success",
                    "Health record updated successfully!"
                )

            except ValueError:
                messagebox.showerror(
                    "Error",
                    "Enter a valid date and positive measurements"
                )

        tk.Button(
            edit_window,
            text="Save Changes",
            command=save_update,
            bg="#2196F3",
            fg="white"
        ).pack(pady=15)

    # Buttons
    button_frame = tk.Frame(window, bg="#f0f4f8")
    button_frame.pack(pady=15)

    tk.Button(
        button_frame,
        text="Update Record",
        command=update_record,
        width=18
    ).pack(side="left", padx=10)

    tk.Button(
        button_frame,
        text="Delete Record",
        command=delete_record,
        width=18
    ).pack(side="left", padx=10)

    tk.Button(
        button_frame,
        text="Refresh",
        command=load_records,
        width=18
    ).pack(side="left", padx=10)

    load_records()


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    open_history(1)
    root.mainloop()
