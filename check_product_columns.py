from database import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(Product)")

columns = cursor.fetchall()

print("Product Table Columns:\n")

for column in columns:
    print(column["name"])

conn.close()