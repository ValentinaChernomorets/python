import sqlite3

connect = sqlite3.connect("users.db")
cursor = connect.cursor()

# Create table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER
    )
''')

# Add users
cursor.execute(
    "INSERT INTO users (name, age) VALUES (?, ?)",
    ('Ира', 10)
)

cursor.execute(
    "INSERT INTO users (name, age) VALUES (?, ?)",
    ('Вася', 20)
)

cursor.execute(
    "INSERT INTO users (name, age) VALUES (?, ?)",
    ('Коля', 15)
)

connect.commit()

cursor.execute("SELECT * FROM users")
users = cursor.fetchall()
for user in users:
    print(user)

connect.close()