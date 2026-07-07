import sqlite3

DATABASE_NAME = "inventory.db"

def get_connection():
    conn = sqlite3.connect(DATABASE_NAME, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA busy_timeout = 30000")
    return conn
def create_phase5_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Purchase Orders Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS purchase_orders (
            purchase_order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            supplier_id INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            expected_delivery_date TEXT NOT NULL,
            order_status TEXT NOT NULL DEFAULT 'Pending',
            FOREIGN KEY (supplier_id) REFERENCES Supplier(Supplier_ID)
        )
    """)

    # Sales Orders Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales_orders (
            sales_order_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            order_status TEXT NOT NULL DEFAULT 'Pending',
            FOREIGN KEY (product_id) REFERENCES Product(Product_ID)
        )
    """)

    # Product Movement Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS product_movements (
            movement_id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            movement_type TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            movement_date TEXT NOT NULL,
            remarks TEXT,
            FOREIGN KEY (product_id) REFERENCES Product(Product_ID)
        )
    """)

        # Batch Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS batches (
            batch_id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            batch_number TEXT UNIQUE NOT NULL,
            manufacturing_date TEXT NOT NULL,
            expiry_date TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            FOREIGN KEY (product_id) REFERENCES Product(Product_ID)
        )
    """)
# Invoice Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            invoice_id INTEGER PRIMARY KEY AUTOINCREMENT,
            supplier_id INTEGER NOT NULL,
            purchase_order_id INTEGER NOT NULL,
            invoice_date TEXT NOT NULL,
            invoice_amount REAL NOT NULL,
            payment_status TEXT NOT NULL,
            FOREIGN KEY (supplier_id) REFERENCES Supplier(Supplier_ID),
            FOREIGN KEY (purchase_order_id) REFERENCES Purchase(Purchase_ID)
        )
    """)

        # Supplier Return Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS supplier_returns (
            return_id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            supplier_id INTEGER NOT NULL,
            batch_id INTEGER NOT NULL,
            return_quantity INTEGER NOT NULL,
            return_reason TEXT NOT NULL,
            return_date TEXT NOT NULL,
            FOREIGN KEY (product_id) REFERENCES Product(Product_ID),
            FOREIGN KEY (supplier_id) REFERENCES Supplier(Supplier_ID),
            FOREIGN KEY (batch_id) REFERENCES batches(batch_id)
        )
    """)

    # Inventory Reconciliation Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inventory_reconciliation (
            reconciliation_id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            physical_stock INTEGER NOT NULL,
            system_stock INTEGER NOT NULL,
            difference INTEGER NOT NULL,
            verification_date TEXT NOT NULL,
            FOREIGN KEY (product_id) REFERENCES Product(product_id)
        )
    """)


    conn.commit()
    conn.close()

    
# Test Connection
# Test Connection
if __name__ == "__main__":

    # Create Phase 5 tables
    create_phase5_tables()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    print("Tables in Database:")

    for table in tables:
        print(table["name"])

    conn.close()