
import sqlite3
from security import hash_password

conn = sqlite3.connect("health.db")
cursor = conn.cursor()

cursor.execute("SELECT id, password FROM users")
users = cursor.fetchall()

for user_id, password in users:

    if ":" not in password:
        hashed = hash_password(password)

        cursor.execute(
            "UPDATE users SET password = ? WHERE id = ?",
            (hashed, user_id)
        )

conn.commit()
conn.close()

print("Existing passwords secured successfully!")
