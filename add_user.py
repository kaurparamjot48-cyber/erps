import sqlite3

# Connect Database
conn = sqlite3.connect("erp.db")
cursor = conn.cursor()

# Users to Add
users = [
    ("admin", "123"),
    ("manager", "123"),
    ("employee", "123"),
    ("hr", "123")
]

# Insert Users if Not Exists
for username, password in users:

    cursor.execute(
        "SELECT * FROM users WHERE username=?",
        (username,)
    )

    existing_user = cursor.fetchone()

    if existing_user:
        print(f"{username} already exists")
    else:
        cursor.execute(
            """
            INSERT INTO users(username, password)
            VALUES(?, ?)
            """,
            (username, password)
        )

        print(f"{username} added successfully")

# Save Changes
conn.commit()

# Close Connection
conn.close()

print("\nAll users processed successfully.")