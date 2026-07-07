from database import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
INSERT INTO Product_Movement
(product_id, movement_type, quantity, movement_date, remarks)
VALUES (?, ?, ?, ?, ?)
""", (
    1,
    "Return",
    2,
    "2026-07-06 12:30:00",
    "Manual Test"
))

conn.commit()
conn.close()

print("Record Added Successfully")