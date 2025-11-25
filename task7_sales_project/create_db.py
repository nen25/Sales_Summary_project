import sqlite3

# Create SQLite DB
conn = sqlite3.connect("sales_data.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    quantity INTEGER,
    price REAL
)
""")

# Sample tiny dataset
sample_data = [
    ("Laptop", 3, 45000),
    ("Laptop", 2, 45000),
    ("Mouse", 10, 500),
    ("Keyboard", 5, 1200),
    ("Monitor", 2, 15000),
    ("Mouse", 4, 500)
]

cursor.executemany("INSERT INTO sales (product, quantity, price) VALUES (?, ?, ?)", sample_data)

conn.commit()
conn.close()

print("sales_data.db created successfully!")
