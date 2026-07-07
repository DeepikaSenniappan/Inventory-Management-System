from database import get_connection


def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # ==========================================================
    # SUPPLIER TABLE
    # ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Supplier(

        supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,

        supplier_name TEXT NOT NULL,

        phone TEXT,

        email TEXT

    )

    """)

    # ==========================================================
    # CATEGORY TABLE
    # ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Category(

        category_id INTEGER PRIMARY KEY AUTOINCREMENT,

        category_name TEXT UNIQUE NOT NULL

    )

    """)

    # ==========================================================
    # PRODUCT TABLE (PHASE 3 UPDATED)
    # ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Product(

        product_id INTEGER PRIMARY KEY AUTOINCREMENT,

        product_name TEXT NOT NULL,

        category TEXT,

        price REAL NOT NULL,

        quantity INTEGER DEFAULT 0,

        minimum_stock INTEGER DEFAULT 5,

        supplier_id INTEGER,

        serial_number TEXT UNIQUE,

        manufacturing_date TEXT,

        expiry_date TEXT,

        status TEXT DEFAULT 'Available',

        FOREIGN KEY(supplier_id)

        REFERENCES Supplier(supplier_id)

    )

    """)

    # ==========================================================
    # PURCHASE TABLE
    # ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Purchase(

        purchase_id INTEGER PRIMARY KEY AUTOINCREMENT,

        product_id INTEGER,

        supplier_id INTEGER,

        quantity INTEGER,

        purchase_price REAL,

        purchase_date TEXT,

        FOREIGN KEY(product_id)

        REFERENCES Product(product_id),

        FOREIGN KEY(supplier_id)

        REFERENCES Supplier(supplier_id)

    )

    """)

    # ==========================================================
    # SALES TABLE
    # ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Sales(

        sale_id INTEGER PRIMARY KEY AUTOINCREMENT,

        product_id INTEGER,

        quantity INTEGER,

        selling_price REAL,

        sale_date TEXT,

        FOREIGN KEY(product_id)

        REFERENCES Product(product_id)

    )

    """)

    # ==========================================================
    # INVENTORY TRANSACTION TABLE
    # ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Inventory_Transaction(

        transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,

        product_id INTEGER,

        transaction_type TEXT,

        quantity INTEGER,

        transaction_date TEXT,

        FOREIGN KEY(product_id)

        REFERENCES Product(product_id)

    )

    """)

    # ==========================================================
    # INVENTORY AUDIT TABLE (NEW)
    # ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Inventory_Audit(

        audit_id INTEGER PRIMARY KEY AUTOINCREMENT,

        product_id INTEGER,

        previous_quantity INTEGER,

        updated_quantity INTEGER,

        action_performed TEXT,

        action_datetime TEXT,

        FOREIGN KEY(product_id)

        REFERENCES Product(product_id)

    )

    """)

    # ==========================================================
    # ACTIVITY LOG TABLE
    # ==========================================================

    

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Activity_Log(

        log_id INTEGER PRIMARY KEY AUTOINCREMENT,

        activity TEXT,

        activity_time TEXT,

        module_name TEXT,

        action_performed TEXT,

        user_name TEXT,

        action_datetime TEXT

    )

    """)

    cursor.execute("PRAGMA table_info(Activity_Log)")
    activity_log_columns = {row["name"] for row in cursor.fetchall()}

    if "activity" not in activity_log_columns:
        cursor.execute("ALTER TABLE Activity_Log ADD COLUMN activity TEXT")

    if "activity_time" not in activity_log_columns:
        cursor.execute("ALTER TABLE Activity_Log ADD COLUMN activity_time TEXT")

    if "module_name" not in activity_log_columns:
        cursor.execute("ALTER TABLE Activity_Log ADD COLUMN module_name TEXT")

    if "action_performed" not in activity_log_columns:
        cursor.execute("ALTER TABLE Activity_Log ADD COLUMN action_performed TEXT")

    if "user_name" not in activity_log_columns:
        cursor.execute("ALTER TABLE Activity_Log ADD COLUMN user_name TEXT")

    if "action_datetime" not in activity_log_columns:
        cursor.execute("ALTER TABLE Activity_Log ADD COLUMN action_datetime TEXT")
# ==========================================================
# WAREHOUSE TABLE (PHASE 4)
# ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Warehouse(

        warehouse_id INTEGER PRIMARY KEY AUTOINCREMENT,

        warehouse_name TEXT UNIQUE NOT NULL,

        location TEXT NOT NULL,

        capacity INTEGER NOT NULL

    )

    """)

    # ==========================================================
    # PRODUCT WAREHOUSE TABLE
    # ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Product_Warehouse(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        product_id INTEGER NOT NULL,

        warehouse_id INTEGER NOT NULL,

        quantity INTEGER DEFAULT 0,

        FOREIGN KEY(product_id)
        REFERENCES Product(product_id),

        FOREIGN KEY(warehouse_id)
        REFERENCES Warehouse(warehouse_id)

    )

    """)

# ==========================================================
# STOCK TRANSFER TABLE
# ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Stock_Transfer(

        transfer_id INTEGER PRIMARY KEY AUTOINCREMENT,

        product_id INTEGER NOT NULL,

        from_warehouse INTEGER NOT NULL,

        to_warehouse INTEGER NOT NULL,

        quantity INTEGER NOT NULL,

        transfer_date TEXT NOT NULL,

        FOREIGN KEY(product_id)
            REFERENCES Product(product_id),

        FOREIGN KEY(from_warehouse)
            REFERENCES Warehouse(warehouse_id),

        FOREIGN KEY(to_warehouse)
            REFERENCES Warehouse(warehouse_id)

    )

    """)

    # ==========================================================
    # PRODUCT RETURN TABLE
    # ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Product_Return(

        return_id INTEGER PRIMARY KEY AUTOINCREMENT,

        product_id INTEGER NOT NULL,

        quantity INTEGER NOT NULL,

        return_reason TEXT,

        return_date TEXT,

        FOREIGN KEY(product_id)
        REFERENCES Product(product_id)

    )

    """)

    # ==========================================================
    # PURCHASE ORDER TABLE (PHASE 5)
    # ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Purchase_Order(

        purchase_order_id INTEGER PRIMARY KEY AUTOINCREMENT,

        supplier_id INTEGER NOT NULL,

        order_date TEXT NOT NULL,

        expected_delivery_date TEXT NOT NULL,

        order_status TEXT DEFAULT 'Pending',

        FOREIGN KEY(supplier_id)
            REFERENCES Supplier(supplier_id)

    )

    """)

    # ==========================================================
    # SALES ORDER TABLE
    # ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Sales_Order(

        sales_order_id INTEGER PRIMARY KEY AUTOINCREMENT,

        customer_name TEXT NOT NULL,

        product_id INTEGER NOT NULL,

        quantity INTEGER NOT NULL,

        order_date TEXT NOT NULL,

        order_status TEXT DEFAULT 'Pending',

        FOREIGN KEY(product_id)
            REFERENCES Product(product_id)

    )

    """)

    # ==========================================================
    # PRODUCT MOVEMENT TABLE
    # ==========================================================

    cursor.execute("""

    CREATE TABLE IF NOT EXISTS Product_Movement(

        movement_id INTEGER PRIMARY KEY AUTOINCREMENT,

        product_id INTEGER NOT NULL,

        movement_type TEXT NOT NULL,

        quantity INTEGER NOT NULL,

        movement_date TEXT NOT NULL,

        remarks TEXT,

        FOREIGN KEY(product_id)
            REFERENCES Product(product_id)

    )

    """)

    conn.commit()

    conn.close()


if __name__ == "__main__":

    create_tables()

    print("All Tables Created Successfully")
