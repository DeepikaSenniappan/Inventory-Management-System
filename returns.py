from database import get_connection
from datetime import datetime
from activity import add_activity


# ==========================================================
# RETURN PRODUCT
# ==========================================================

def return_product():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        product_id = int(input("Enter Product ID : "))
        quantity = int(input("Return Quantity : "))
    except ValueError:
        print("Invalid Input.")
        conn.close()
        return

    # Validate Return Quantity
    if quantity <= 0:
        print("Return Quantity must be greater than zero.")
        conn.close()
        return

    reason = input("Return Reason : ").strip()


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

    # Update Product Stock
    cursor.execute("""
        UPDATE Product
        SET quantity = quantity + ?
        WHERE product_id=?
    """, (quantity, product_id))

    # Save Return History
    cursor.execute("""
        INSERT INTO Product_Return
        (product_id, quantity, return_reason, return_date)
        VALUES (?, ?, ?, ?)
    """, (
        product_id,
        quantity,
        reason,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()

    add_activity(
        "Return",
        "Product Returned"
    )
    conn.close()

    print("Product Returned Successfully.")


# ==========================================================
# RETURN HISTORY
# ==========================================================

def return_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT

            pr.return_id,
            p.product_name,
            pr.quantity,
            pr.return_reason,
            pr.return_date

        FROM Product_Return pr

        JOIN Product p
        ON pr.product_id = p.product_id

        ORDER BY pr.return_id DESC

    """)

    rows = cursor.fetchall()

    if not rows:
        print("No Return History Found.")
        conn.close()
        return

    print("\n========== PRODUCT RETURN HISTORY ==========")

    for row in rows:

        print("------------------------------------------")
        print("Return ID      :", row["return_id"])
        print("Product        :", row["product_name"])
        print("Quantity       :", row["quantity"])
        print("Reason         :", row["return_reason"])
        print("Return Date    :", row["return_date"])

    conn.close()
