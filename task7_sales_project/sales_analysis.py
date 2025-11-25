import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to DB
conn = sqlite3.connect("sales_data.db")

# SQL Query
query = """
SELECT 
    product, 
    SUM(quantity) AS total_qty,
    SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
"""

# Read into pandas
df = pd.read_sql_query(query, conn)

# Print summary
print("\n===== SALES SUMMARY =====")
print(df)

# Plot bar chart
plt.figure(figsize=(8,5))
plt.bar(df["product"], df["revenue"])
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

conn.close()
