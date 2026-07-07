from database import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS inventory_reconciliation(
    reconciliation_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    physical_stock INTEGER NOT NULL,
    system_stock INTEGER NOT NULL,
    difference INTEGER NOT NULL,
    verification_date TEXT NOT NULL,
    FOREIGN KEY(product_id) REFERENCES Product(product_id)
)
""")

conn.commit()
conn.close()

print("Inventory Reconciliation Table Created Successfully.")