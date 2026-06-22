import sqlite3
import pandas as pd

conn = sqlite3.connect("chinook.db")

# Read SQL table into DataFrame 
df = pd.read_sql("SELECT * FROM employees", conn) 
print(df) 

# Write DataFrame to SQL 
df.to_sql("employees_copy", conn, if_exists="replace", index=False) 


cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")

tables = cursor.fetchall()

print("Tables in database:")
for table in tables:
    print(table[0])

conn.close()
