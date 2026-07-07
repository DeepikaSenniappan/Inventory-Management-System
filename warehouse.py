from database import get_connection
from activity import add_activity


# ==========================================================
# ADD WAREHOUSE
# ==========================================================

def add_warehouse():

    conn = get_connection()
    cursor = conn.cursor()

    warehouse_name = input("Enter Warehouse Name : ").strip()
    location = input("Enter Location : ").strip()

    try:
        capacity = int(input("Enter Capacity : "))
    except ValueError:
        print("Capacity must be a number.")
        conn.close()
        return

    # Capacity Validation
    if capacity <= 0:
        print("Capacity must be greater than zero.")
        conn.close()
        return

    # Duplicate Warehouse Check
    cursor.execute(
        "SELECT * FROM Warehouse WHERE warehouse_name=?",
        (warehouse_name,)
    )

    if cursor.fetchone():
        print("Warehouse already exists.")
        conn.close()
        return

    cursor.execute("""
        INSERT INTO Warehouse
        (warehouse_name, location, capacity)
        VALUES (?, ?, ?)
    """, (warehouse_name, location, capacity))

    conn.commit()

    add_activity(
        "Warehouse",
        "Warehouse Added"
)

    conn.close()

    print("Warehouse Added Successfully.")


# ==========================================================
# VIEW WAREHOUSES
# ==========================================================

def view_warehouses():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Warehouse")

    rows = cursor.fetchall()

    if not rows:
        print("No Warehouses Found.")
        conn.close()
        return

    print("\n========== WAREHOUSE LIST ==========")

    for row in rows:

        print("--------------------------------")
        print("Warehouse ID   :", row["warehouse_id"])
        print("Warehouse Name :", row["warehouse_name"])
        print("Location       :", row["location"])
        print("Capacity       :", row["capacity"])

    conn.close()


# ==========================================================
# ASSIGN PRODUCT TO WAREHOUSE
# ==========================================================

def assign_product_to_warehouse():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        product_id = int(input("Enter Product ID : "))
        warehouse_id = int(input("Enter Warehouse ID : "))
        quantity = int(input("Enter Quantity : "))
    except ValueError:
        print("Invalid Input.")
        conn.close()
        return

    if quantity <= 0:
        print("Quantity must be greater than zero.")
        conn.close()
        return

    # Check Product
    cursor.execute(
        "SELECT * FROM Product WHERE product_id=?",
        (product_id,)
    )

    product = cursor.fetchone()

    if product is None:
        print("Product Not Found.")
        conn.close()
        return

    # Available Stock Check
    available_stock = product["quantity"]

    if quantity > available_stock:
        print("Not enough stock available.")
        conn.close()
        return

    # Check Warehouse
    cursor.execute(
        "SELECT * FROM Warehouse WHERE warehouse_id=?",
        (warehouse_id,)
    )

    warehouse = cursor.fetchone()

    if warehouse is None:
        print("Warehouse Not Found.")
        conn.close()
        return

    # Warehouse Capacity Validation
    cursor.execute("""
        SELECT IFNULL(SUM(quantity),0) AS total_stock
        FROM Product_Warehouse
        WHERE warehouse_id=?
    """, (warehouse_id,))

    current_stock = cursor.fetchone()["total_stock"]

    if current_stock + quantity > warehouse["capacity"]:
        print("Warehouse Capacity Exceeded.")
        conn.close()
        return

    # Check Existing Mapping
    cursor.execute("""
        SELECT *
        FROM Product_Warehouse
        WHERE product_id=?
        AND warehouse_id=?
    """, (product_id, warehouse_id))

    existing = cursor.fetchone()

    if existing:

        cursor.execute("""
            UPDATE Product_Warehouse
            SET quantity = quantity + ?
            WHERE product_id=?
            AND warehouse_id=?
        """, (quantity, product_id, warehouse_id))

    else:

        cursor.execute("""
            INSERT INTO Product_Warehouse
            (product_id, warehouse_id, quantity)
            VALUES (?, ?, ?)
        """, (product_id, warehouse_id, quantity))

    # Reduce Product Stock
    cursor.execute("""
        UPDATE Product
        SET quantity = quantity - ?
        WHERE product_id=?
    """, (quantity, product_id))

    conn.commit()

    add_activity(
        "Warehouse",
        "Product Assigned to Warehouse"
    )
    conn.close()

    print("Product Assigned Successfully.")


# ==========================================================
# WAREHOUSE WISE STOCK
# ==========================================================

def warehouse_wise_stock():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT

            Warehouse.warehouse_name,

            Product.product_name,

            Product_Warehouse.quantity

        FROM Product_Warehouse

        JOIN Product
        ON Product.product_id = Product_Warehouse.product_id

        JOIN Warehouse
        ON Warehouse.warehouse_id = Product_Warehouse.warehouse_id

        ORDER BY Warehouse.warehouse_name

    """)

    rows = cursor.fetchall()

    if not rows:
        print("No Warehouse Stock Available.")
        conn.close()
        return

    print("\n========== WAREHOUSE STOCK ==========")

    for row in rows:

        print("--------------------------------")
        print("Warehouse :", row["warehouse_name"])
        print("Product   :", row["product_name"])
        print("Quantity  :", row["quantity"])

    conn.close()