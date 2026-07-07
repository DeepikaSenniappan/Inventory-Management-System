from database import get_connection
from datetime import datetime
from activity import add_activity


# ==========================================================
# TRANSFER STOCK
# ==========================================================

def transfer_stock():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        product_id = int(input("Enter Product ID : "))
        from_warehouse = int(input("From Warehouse ID : "))
        to_warehouse = int(input("To Warehouse ID : "))
        quantity = int(input("Enter Quantity : "))
    except ValueError:
        print("Invalid Input.")
        conn.close()
        return

    # Validate Transfer Quantity
    if quantity <= 0:
        print("Transfer Quantity must be greater than zero.")
        conn.close()
        return

    if quantity <= 0:
        print("Transfer Quantity must be greater than zero.")
        conn.close()
        return

    if from_warehouse == to_warehouse:
        print("Source and Destination Warehouse cannot be same.")
        conn.close()
        return

    # Check Product
    cursor.execute(
        "SELECT * FROM Product WHERE product_id=?",
        (product_id,)
    )

    if cursor.fetchone() is None:
        print("Product Not Found.")
        conn.close()
        return

    # Check Source Warehouse
    cursor.execute(
        "SELECT * FROM Warehouse WHERE warehouse_id=?",
        (from_warehouse,)
    )

    if cursor.fetchone() is None:
        print("Source Warehouse Not Found.")
        conn.close()
        return

    # Check Destination Warehouse
    cursor.execute(
        "SELECT * FROM Warehouse WHERE warehouse_id=?",
        (to_warehouse,)
    )

    if cursor.fetchone() is None:
        print("Destination Warehouse Not Found.")
        conn.close()
        return

    # Check Stock in Source Warehouse
    cursor.execute("""
        SELECT quantity
        FROM Product_Warehouse
        WHERE product_id=? AND warehouse_id=?
    """, (product_id, from_warehouse))

    stock = cursor.fetchone()

    if stock is None:
        print("Product not available in Source Warehouse.")
        conn.close()
        return

    if stock["quantity"] < quantity:
        print("Insufficient Stock in Source Warehouse.")
        conn.close()
        return

    if stock["quantity"] < quantity:
        print("Insufficient Stock in Source Warehouse.")
        conn.close()
        return

    # Reduce stock from source warehouse
    cursor.execute("""
        UPDATE Product_Warehouse
        SET quantity = quantity - ?
        WHERE product_id=? AND warehouse_id=?
    """, (quantity, product_id, from_warehouse))

    # Check if destination already has this product
    cursor.execute("""
        SELECT quantity
        FROM Product_Warehouse
        WHERE product_id=? AND warehouse_id=?
    """, (product_id, to_warehouse))

    destination = cursor.fetchone()

    if destination:

        cursor.execute("""
            UPDATE Product_Warehouse
            SET quantity = quantity + ?
            WHERE product_id=? AND warehouse_id=?
        """, (quantity, product_id, to_warehouse))

    else:

        cursor.execute("""
            INSERT INTO Product_Warehouse
            (product_id, warehouse_id, quantity)
            VALUES (?, ?, ?)
        """, (product_id, to_warehouse, quantity))

    conn.commit()
    # Activity Log
    add_activity(
        "Transfer",
        "Stock Transferred"
)
    conn.close()

    print("Stock Transferred Successfully.")


# ==========================================================
# TRANSFER HISTORY
# ==========================================================

def view_transfer_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT
            st.transfer_id,
            p.product_name,
            w1.warehouse_name AS from_warehouse,
            w2.warehouse_name AS to_warehouse,
            st.quantity,
            st.transfer_date

        FROM Stock_Transfer st

        JOIN Product p
        ON st.product_id = p.product_id

        JOIN Warehouse w1
        ON st.from_warehouse = w1.warehouse_id

        JOIN Warehouse w2
        ON st.to_warehouse = w2.warehouse_id

        ORDER BY st.transfer_id DESC

    """)

    rows = cursor.fetchall()

    if not rows:
        print("No Transfer History Found.")
        conn.close()
        return

    print("\n========== STOCK TRANSFER HISTORY ==========")

    for row in rows:

        print("------------------------------------------")
        print("Transfer ID      :", row["transfer_id"])
        print("Product          :", row["product_name"])
        print("From Warehouse   :", row["from_warehouse"])
        print("To Warehouse     :", row["to_warehouse"])
        print("Quantity         :", row["quantity"])
        print("Transfer Date    :", row["transfer_date"])

    conn.close()