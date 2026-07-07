from database import get_connection
from datetime import datetime
from utils import update_product_status, inventory_audit
from activity import add_activity, log_activity
from validators import validate_purchase_order


# =====================================================
# PURCHASE STOCK
# =====================================================

def purchase_stock():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))
        supplier_id = int(input("Enter Supplier ID : "))
        quantity = int(input("Enter Purchase Quantity : "))
        purchase_price = float(input("Enter Purchase Price : "))

        if quantity <= 0:

            print("Quantity should be greater than zero.")
            return

        if purchase_price <= 0:

            print("Purchase Price should be greater than zero.")
            return

        cursor.execute("""

        SELECT *

        FROM Product

        WHERE product_id=?

        """, (product_id,))

        product = cursor.fetchone()

        if product is None:

            print("Product Not Found")
            return

        cursor.execute("""

        SELECT *

        FROM Supplier

        WHERE supplier_id=?

        """, (supplier_id,))

        supplier = cursor.fetchone()

        if supplier is None:

            print("Supplier Not Found")
            return

        old_quantity = product["quantity"]
        new_quantity = old_quantity + quantity

        cursor.execute("""

        UPDATE Product

        SET quantity=?

        WHERE product_id=?

        """, (new_quantity, product_id))

        update_product_status(cursor, product_id)

        inventory_audit(
            cursor,
            product_id,
            old_quantity,
            new_quantity,
            "Purchase"
        )

        cursor.execute("""

        INSERT INTO Purchase(

            product_id,
            supplier_id,
            quantity,
            purchase_price,
            purchase_date

        )

        VALUES(?,?,?,?,?)

        """, (

            product_id,
            supplier_id,
            quantity,
            purchase_price,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        ))

        cursor.execute("""

        INSERT INTO Inventory_Transaction(

            product_id,
            transaction_type,
            quantity,
            transaction_date

        )

        VALUES(?,?,?,?)

        """, (

            product_id,
            "Purchase",
            quantity,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        ))

        cursor.execute("""

        INSERT INTO Activity_Log(

            activity,
            activity_time

        )

        VALUES(?,?)

        """, (

            f"Purchased {quantity} units of Product ID {product_id}",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        ))

        conn.commit()

        print("\n===================================")
        print("Purchase Completed Successfully")
        print("===================================")
        print("Updated Stock :", new_quantity)

    except Exception as e:

        conn.rollback()
        print("Error :", e)

    finally:

        conn.close()
from database import get_connection
from datetime import datetime
from utils import update_product_status, inventory_audit


# =====================================================
# PURCHASE STOCK
# =====================================================

def purchase_stock():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))
        supplier_id = int(input("Enter Supplier ID : "))
        quantity = int(input("Enter Purchase Quantity : "))
        purchase_price = float(input("Enter Purchase Price : "))

        if quantity <= 0:

            print("Quantity should be greater than zero.")
            return

        if purchase_price <= 0:

            print("Purchase Price should be greater than zero.")
            return

        cursor.execute("""

        SELECT *

        FROM Product

        WHERE product_id=?

        """, (product_id,))

        product = cursor.fetchone()

        if product is None:

            print("Product Not Found")
            return

        cursor.execute("""

        SELECT *

        FROM Supplier

        WHERE supplier_id=?

        """, (supplier_id,))

        supplier = cursor.fetchone()

        if supplier is None:

            print("Supplier Not Found")
            return

        old_quantity = product["quantity"]
        new_quantity = old_quantity + quantity

        cursor.execute("""

        UPDATE Product

        SET quantity=?

        WHERE product_id=?

        """, (new_quantity, product_id))

        update_product_status(cursor, product_id)

        inventory_audit(
            cursor,
            product_id,
            old_quantity,
            new_quantity,
            "Purchase"
        )

        cursor.execute("""

        INSERT INTO Purchase(

            product_id,
            supplier_id,
            quantity,
            purchase_price,
            purchase_date

        )

        VALUES(?,?,?,?,?)

        """, (

            product_id,
            supplier_id,
            quantity,
            purchase_price,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        ))

        cursor.execute("""

        INSERT INTO Inventory_Transaction(

            product_id,
            transaction_type,
            quantity,
            transaction_date

        )

        VALUES(?,?,?,?)

        """, (

            product_id,
            "Purchase",
            quantity,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        ))
        
        
        # Activity Log
        log_activity(cursor,
            "Purchase",
            "Stock Purchased"
        )

        conn.commit()
        
        print("\n===================================")
        print("Purchase Successful")
        print("===================================")
        print("Updated Stock :", new_quantity)

    except Exception as e:

        conn.rollback()
        print("Error :", e)

    finally:

        conn.close()

# =====================================================
# VIEW PURCHASE HISTORY
# =====================================================

def view_purchase_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Purchase.purchase_id,

        Product.product_name,

        Supplier.supplier_name,

        Purchase.quantity,

        Purchase.purchase_price,

        Purchase.purchase_date

    FROM Purchase

    INNER JOIN Product

    ON Purchase.product_id = Product.product_id

    INNER JOIN Supplier

    ON Purchase.supplier_id = Supplier.supplier_id

    ORDER BY Purchase.purchase_date DESC

    """)

    rows = cursor.fetchall()

    print("\n============== PURCHASE HISTORY ==============")

    if len(rows) == 0:

        print("No Purchase Records")

    else:

        for row in rows:

            print("----------------------------------------")
            print("Purchase ID    :", row["purchase_id"])
            print("Product        :", row["product_name"])
            print("Supplier       :", row["supplier_name"])
            print("Quantity       :", row["quantity"])
            print("Purchase Price :", row["purchase_price"])
            print("Purchase Date  :", row["purchase_date"])

    conn.close()


# =====================================================
# MONTHLY PURCHASE SUMMARY
# =====================================================

def monthly_purchase_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        strftime('%Y-%m', purchase_date) AS month,

        COUNT(*) AS total_orders,

        SUM(quantity) AS total_quantity,

        SUM(quantity * purchase_price) AS total_amount

    FROM Purchase

    GROUP BY month

    ORDER BY month DESC

    """)

    rows = cursor.fetchall()

    print("\n========== MONTHLY PURCHASE SUMMARY ==========")

    if len(rows) == 0:

        print("No Purchase Records")

    else:

        for row in rows:

            print("--------------------------------")
            print("Month        :", row["month"])
            print("Orders       :", row["total_orders"])
            print("Quantity     :", row["total_quantity"])
            print("Amount       :", round(row["total_amount"], 2))

    conn.close()


# =====================================================
# SUPPLIER PURCHASE SUMMARY
# =====================================================

def supplier_purchase_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Supplier.supplier_name,

        COUNT(Purchase.purchase_id) AS total_orders,

        SUM(Purchase.quantity) AS total_quantity,

        SUM(Purchase.quantity * Purchase.purchase_price) AS total_amount

    FROM Purchase

    INNER JOIN Supplier

    ON Purchase.supplier_id = Supplier.supplier_id

    GROUP BY Supplier.supplier_name

    ORDER BY total_amount DESC

    """)

    rows = cursor.fetchall()

    print("\n========== SUPPLIER PURCHASE SUMMARY ==========")

    if len(rows) == 0:

        print("No Purchase Records")

    else:

        for row in rows:

            print("--------------------------------")
            print("Supplier     :", row["supplier_name"])
            print("Orders       :", row["total_orders"])
            print("Quantity     :", row["total_quantity"])
            print("Amount       :", round(row["total_amount"], 2))

    conn.close()

# =====================================================
# CREATE PURCHASE ORDER (PHASE 5)
# =====================================================

def create_purchase_order():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        supplier_id = int(input("Enter Supplier ID : "))
        order_date = input("Enter Order Date (YYYY-MM-DD) : ")
        expected_delivery_date = input("Enter Expected Delivery Date (YYYY-MM-DD) : ")

        # Check Supplier
        cursor.execute("""

        SELECT *

        FROM Supplier

        WHERE supplier_id=?

        """, (supplier_id,))

        supplier = cursor.fetchone()

        if supplier is None:

            print("Supplier Not Found")
            return

        is_valid, message = validate_purchase_order(
            supplier_id,
            order_date,
            expected_delivery_date
        )

        if not is_valid:
            print(message)
            return

        cursor.execute("""

        INSERT INTO Purchase_Order(

            supplier_id,
            order_date,
            expected_delivery_date,
            order_status

        )

        VALUES(?,?,?,?)

        """, (

            supplier_id,
            order_date,
            expected_delivery_date,
            "Pending"

        ))

        conn.commit()

        print("\n===================================")
        print("Purchase Order Created Successfully")
        print("===================================")

    except Exception as e:

        conn.rollback()
        print("Error :", e)

    finally:

        conn.close()

# =====================================================
# VIEW PURCHASE ORDERS (PHASE 5)
# =====================================================

def view_purchase_orders():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""

        SELECT

            po.purchase_order_id,
            s.supplier_name,
            po.order_date,
            po.expected_delivery_date,
            po.order_status

        FROM Purchase_Order po

        INNER JOIN Supplier s

        ON po.supplier_id = s.supplier_id

        ORDER BY po.purchase_order_id DESC

        """)

        rows = cursor.fetchall()

        print("\n=========== PURCHASE ORDERS ===========")

        if len(rows) == 0:

            print("No Purchase Orders Found")

        else:

            for row in rows:

                print("--------------------------------------")
                print("Purchase Order ID      :", row["purchase_order_id"])
                print("Supplier Name          :", row["supplier_name"])
                print("Order Date             :", row["order_date"])
                print("Expected Delivery Date :", row["expected_delivery_date"])
                print("Order Status           :", row["order_status"])

    except Exception as e:

        print("Error :", e)

    finally:

        conn.close()

# =====================================================
# UPDATE PURCHASE ORDER STATUS (PHASE 5)
# =====================================================

def update_purchase_order_status():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        purchase_order_id = int(input("Enter Purchase Order ID : "))

        cursor.execute("""

        SELECT *

        FROM Purchase_Order

        WHERE purchase_order_id=?

        """, (purchase_order_id,))

        order = cursor.fetchone()

        if order is None:

            print("Purchase Order Not Found")
            return

        print("\nAvailable Status")
        print("1. Pending")
        print("2. Delivered")
        print("3. Cancelled")

        choice = input("Select Status : ")

        if choice == "1":
            status = "Pending"

        elif choice == "2":
            status = "Delivered"

        elif choice == "3":
            status = "Cancelled"

        else:
            print("Invalid Choice")
            return

        cursor.execute("""

        UPDATE Purchase_Order

        SET order_status=?

        WHERE purchase_order_id=?

        """, (status, purchase_order_id))

        conn.commit()

        print("\n===================================")
        print("Purchase Order Status Updated")
        print("New Status :", status)
        print("===================================")

    except Exception as e:

        conn.rollback()
        print("Error :", e)

    finally:

        conn.close()

# =====================================================
# CANCEL PURCHASE ORDER (PHASE 5)
# =====================================================

def cancel_purchase_order():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        purchase_order_id = int(input("Enter Purchase Order ID : "))

        cursor.execute("""

        SELECT *

        FROM Purchase_Order

        WHERE purchase_order_id=?

        """, (purchase_order_id,))

        order = cursor.fetchone()

        if order is None:

            print("Purchase Order Not Found")
            return

        if order["order_status"] == "Cancelled":

            print("Purchase Order is already Cancelled")
            return

        cursor.execute("""

        UPDATE Purchase_Order

        SET order_status=?

        WHERE purchase_order_id=?

        """, ("Cancelled", purchase_order_id))

        conn.commit()

        print("\n===================================")
        print("Purchase Order Cancelled Successfully")
        print("===================================")

    except Exception as e:

        conn.rollback()
        print("Error :", e)

    finally:

        conn.close()
