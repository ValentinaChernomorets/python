import sqlite3
from pathlib import Path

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

# Create new table 
DB_DIR = Path(__file__).resolve().parent / "database"
DB_DIR.mkdir(exist_ok=True)
DB_NAME = DB_DIR / "school.db"

def create_table():
    """
    Create the applications table.

    Columns:
        id: Unique application identifier.
        telegram_id: Telegram user ID.
        name: Student's name.
        age: Student's age.
        phone: Student's phone number.
    """
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            phone TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

# Function for save data 
def save_application(telegram_id, name, age, phone):
    """
    Save a student application to the database.

    Args:
        telegram_id: Telegram user ID.
        name: Student's name.
        age: Student's age.
        phone: Student's phone number.

    Process:
        Insert application data into the "applications" table.
    """
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO applications
        (telegram_id, name, age, phone)
        VALUES (?, ?, ?, ?)
    """, (telegram_id, name, age, phone))

    connection.commit()
    connection.close()