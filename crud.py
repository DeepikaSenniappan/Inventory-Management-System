from database import get_connection
from datetime import datetime
from utils import update_product_status, inventory_audit
from activity import log_activity
# =====================================================
# PRODUCT MANAGEMENT
# =====================================================

def add_product():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        name = input("Enter Product Name : ")

        category = input("Enter Category : ")

        serial_number = input("Enter Serial Number : ")

        price = float(input("Enter Price : "))

        quantity = int(input("Enter Quantity : "))

        minimum_stock = int(input("Enter Minimum Stock Level : "))

        supplier_id = int(input("Enter Supplier ID : "))

        manufacturing_date = input("Enter Manufacturing Date (YYYY-MM-DD) : ")

        expiry_date = input("Enter Expiry Date (YYYY-MM-DD) : ")

        # ==========================
        # VALIDATION
        # ==========================

        if price <= 0:

            print("Price must be greater than zero.")
            return

        if quantity < 0:

            print("Quantity cannot be negative.")
            return

        if minimum_stock < 0:

            print("Minimum stock cannot be negative.")
            return

        if expiry_date <= manufacturing_date:

            print("Expiry Date must be greater than Manufacturing Date.")
            return

        # ==========================
        # DUPLICATE PRODUCT
        # ==========================

        cursor.execute("""

        SELECT *

        FROM Product

        WHERE product_name=?

        """, (name,))

        if cursor.fetchone():

            print("Product already exists.")
            return

        # ==========================
        # DUPLICATE SERIAL NUMBER
        # ==========================

        cursor.execute("""

        SELECT *

        FROM Product

        WHERE serial_number=?

        """, (serial_number,))

        if cursor.fetchone():

            print("Serial Number already exists.")
            return

        # ==========================
        # SUPPLIER VALIDATION
        # ==========================

        cursor.execute("""

        SELECT *

        FROM Supplier

        WHERE supplier_id=?

        """, (supplier_id,))

        if cursor.fetchone() is None:

            print("Supplier not found.")
            return

        # ==========================
        # INITIAL STATUS
        # ==========================

        today = datetime.now().strftime("%Y-%m-%d")

        if expiry_date < today:

            status = "Expired"

        elif quantity == 0:

            status = "Out of Stock"

        elif quantity <= minimum_stock:

            status = "Low Stock"

        else:

            status = "Available"

        # ==========================
        # INSERT PRODUCT
        # ==========================

        cursor.execute("""

        INSERT INTO Product(

            product_name,
            category,
            price,
            quantity,
            minimum_stock,
            supplier_id,
            serial_number,
            manufacturing_date,
            expiry_date,
            status

        )

        VALUES(?,?,?,?,?,?,?,?,?,?)

        """, (

            name,
            category,
            price,
            quantity,
            minimum_stock,
            supplier_id,
            serial_number,
            manufacturing_date,
            expiry_date,
            status

        ))

        product_id = cursor.lastrowid

        # ==========================
        # INVENTORY AUDIT
        # ==========================

        inventory_audit(

            cursor,
            product_id,
            0,
            quantity,
            "Product Added"

        )
        log_activity(cursor,
            "Product",
            "Product Added"
)

        conn.commit()

        print("\nProduct Added Successfully.")

    except Exception as e:

        conn.rollback()
        print("Error :", e)

    finally:

        conn.close()

# =====================================================
# VIEW PRODUCTS (PHASE 3)
# =====================================================

def view_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT *

    FROM Product

    ORDER BY product_id

    """)

    rows = cursor.fetchall()

    print("\n================ PRODUCT LIST ================")

    if len(rows) == 0:

        print("No Products Found")

    else:

        for row in rows:

            print("--------------------------------------------")
            print("Product ID          :", row["product_id"])
            print("Product Name        :", row["product_name"])
            print("Category            :", row["category"])
            print("Serial Number       :", row["serial_number"])
            print("Price               :", row["price"])
            print("Quantity            :", row["quantity"])
            print("Minimum Stock       :", row["minimum_stock"])
            print("Manufacturing Date  :", row["manufacturing_date"])
            print("Expiry Date         :", row["expiry_date"])
            print("Status              :", row["status"])
            print("Supplier ID         :", row["supplier_id"])

    conn.close()


# =====================================================
# UPDATE PRODUCT (PHASE 3)
# =====================================================

def update_product():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))

        cursor.execute("""

        SELECT *

        FROM Product

        WHERE product_id=?

        """,(product_id,))

        product = cursor.fetchone()

        if product is None:

            print("Product Not Found")
            return

        old_qty = product["quantity"]

        price = float(input("Enter New Price : "))
        quantity = int(input("Enter New Quantity : "))
        minimum_stock = int(input("Enter Minimum Stock : "))
        manufacturing_date = input("Enter Manufacturing Date (YYYY-MM-DD) : ")
        expiry_date = input("Enter Expiry Date (YYYY-MM-DD) : ")

        if price <= 0:

            print("Invalid Price")
            return

        if quantity < 0:

            print("Invalid Quantity")
            return

        if minimum_stock < 0:

            print("Invalid Minimum Stock")
            return

        if expiry_date <= manufacturing_date:

            print("Expiry Date should be after Manufacturing Date")
            return

        cursor.execute("""

        UPDATE Product

        SET

            price=?,
            quantity=?,
            minimum_stock=?,
            manufacturing_date=?,
            expiry_date=?

        WHERE product_id=?

        """,(price,
             quantity,
             minimum_stock,
             manufacturing_date,
             expiry_date,
             product_id))

        # Auto Update Product Status
        update_product_status(cursor, product_id)

        # Inventory Audit
        inventory_audit(cursor,
                        product_id,
                        old_qty,
                        quantity,
                        "Product Updated")
        # Activity Log
        log_activity(cursor,
        "Product",
        "Product Updated"
)
    

        conn.commit()

        print("\nProduct Updated Successfully")

    except Exception as e:

        conn.rollback()
        print("Error :",e)

    finally:

        conn.close()


# =====================================================
# DELETE PRODUCT (PHASE 3)
# =====================================================

def delete_product():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))

        cursor.execute("""

        SELECT *

        FROM Product

        WHERE product_id=?

        """,(product_id,))

        product = cursor.fetchone()

        if product is None:

            print("Product Not Found")
            return

        old_qty = product["quantity"]

        inventory_audit(
            cursor,
             product_id,
             old_qty,    
             0,
             "Product Deleted"
            )

        
        cursor.execute("""

            DELETE FROM Product

            WHERE product_id=?

            """,(product_id,))

        log_activity(cursor,
            "Product",
            "Product Deleted"
                    )


        conn.commit()

        print("\nProduct Deleted Successfully")

    except Exception as e:

        conn.rollback()
        print("Error :",e)

    finally:

        conn.close()

# =====================================================
# SUPPLIER MANAGEMENT (PHASE 3)
# =====================================================

def add_supplier():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        name = input("Enter Supplier Name : ").strip()
        phone = input("Enter Phone Number : ").strip()
        email = input("Enter Email : ").strip()

        if name == "":

            print("Supplier Name Cannot Be Empty")
            return

        cursor.execute("""

        SELECT *

        FROM Supplier

        WHERE supplier_name=?

        """,(name,))

        if cursor.fetchone():

            print("Supplier Already Exists")
            return

        cursor.execute("""

        INSERT INTO Supplier

        (supplier_name,phone,email)

        VALUES(?,?,?)

        """,(name,
             phone,
             email))

        log_activity(cursor,
            "Supplier",
            "Supplier Added"
)

        conn.commit()

        print("\nSupplier Added Successfully")

    except Exception as e:

        conn.rollback()
        print("Error :",e)

    finally:

        conn.close()


# =====================================================
# VIEW SUPPLIERS
# =====================================================

def view_suppliers():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT *

    FROM Supplier

    ORDER BY supplier_id

    """)

    rows = cursor.fetchall()

    print("\n================ SUPPLIER LIST ================")

    if len(rows)==0:

        print("No Suppliers Available")

    else:

        for row in rows:

            print("--------------------------------")
            print("Supplier ID   :",row["supplier_id"])
            print("Supplier Name :",row["supplier_name"])
            print("Phone         :",row["phone"])
            print("Email         :",row["email"])

    conn.close()


# =====================================================
# UPDATE SUPPLIER
# =====================================================

def update_supplier():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        supplier_id = int(input("Enter Supplier ID : "))

        cursor.execute("""

        SELECT *

        FROM Supplier

        WHERE supplier_id=?

        """,(supplier_id,))

        supplier = cursor.fetchone()

        if supplier is None:

            print("Supplier Not Found")
            return

        phone = input("Enter New Phone : ").strip()
        email = input("Enter New Email : ").strip()

        cursor.execute("""

        UPDATE Supplier

        SET

        phone=?,
        email=?

        WHERE supplier_id=?

        """,(phone,
             email,
             supplier_id))

        log_activity(cursor,
            "Supplier",
            "Supplier Updated"
        )
        conn.commit()

        print("\nSupplier Updated Successfully")

    except Exception as e:

        conn.rollback()
        print("Error :",e)

    finally:

        conn.close()


# =====================================================
# DELETE SUPPLIER
# =====================================================

def delete_supplier():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        supplier_id = int(input("Enter Supplier ID : "))

        cursor.execute("""

        SELECT *

        FROM Supplier

        WHERE supplier_id=?

        """,(supplier_id,))

        supplier = cursor.fetchone()

        if supplier is None:

            print("Supplier Not Found")
            return

        cursor.execute("""

        SELECT COUNT(*)

        AS total

        FROM Product

        WHERE supplier_id=?

        """,(supplier_id,))

        count = cursor.fetchone()["total"]

        if count > 0:

            print("Supplier Cannot Be Deleted.")
            print("Products Are Assigned To This Supplier.")
            return

        cursor.execute("""

DELETE FROM Supplier

WHERE supplier_id=?

""",(supplier_id,))

        log_activity(cursor,
            "Supplier",
            "Supplier Deleted"
        )

        conn.commit()

        print("\nSupplier Deleted Successfully")

    except Exception as e:

        conn.rollback()
        print("Error :",e)

    finally:

        conn.close()

# =====================================================
# ADD STOCK (PHASE 3)
# =====================================================

def add_stock():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))
        quantity = int(input("Enter Quantity to Add : "))

        if quantity <= 0:

            print("Quantity should be greater than 0")
            return

        cursor.execute("""

        SELECT *

        FROM Product

        WHERE product_id=?

        """,(product_id,))

        product = cursor.fetchone()

        if product is None:

            print("Product Not Found")
            return

        old_quantity = product["quantity"]

        new_quantity = old_quantity + quantity

        cursor.execute("""

        UPDATE Product

        SET quantity=?

        WHERE product_id=?

        """,(new_quantity,
             product_id))

        # Update Product Status
        update_product_status(cursor, product_id)

        # Inventory Audit
        inventory_audit(
            cursor,
            product_id,
            old_quantity,
            new_quantity,
            "Stock Added"
        )

        # Inventory Transaction
        cursor.execute("""

        INSERT INTO Inventory_Transaction(

        product_id,
        transaction_type,
        quantity,
        transaction_date

        )

        VALUES(?,?,?,?)

        """,(product_id,
             "Stock Added",
             quantity,
             datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

        # Activity Log
        log_activity(cursor,
            "Inventory",
            "Stock Added"
        )

        conn.commit()

        print("\nStock Added Successfully")
        print("Current Stock :", new_quantity)

    except Exception as e:

        conn.rollback()
        print("Error :",e)

    finally:

        conn.close()


# =====================================================
# REDUCE STOCK (PHASE 3)
# =====================================================

def reduce_stock():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))
        quantity = int(input("Enter Quantity to Reduce : "))

        if quantity <= 0:

            print("Quantity should be greater than 0")
            return

        cursor.execute("""

        SELECT *

        FROM Product

        WHERE product_id=?

        """,(product_id,))

        product = cursor.fetchone()

        if product is None:

            print("Product Not Found")
            return

        old_quantity = product["quantity"]

        if old_quantity < quantity:

            print("Insufficient Stock")
            return

        new_quantity = old_quantity - quantity

        cursor.execute("""

        UPDATE Product

        SET quantity=?

        WHERE product_id=?

        """,(new_quantity,
             product_id))

        # Update Product Status
        update_product_status(cursor, product_id)

        # Inventory Audit
        inventory_audit(
            cursor,
            product_id,
            old_quantity,
            new_quantity,
            "Stock Reduced"
        )

        # Inventory Transaction
        cursor.execute("""

        INSERT INTO Inventory_Transaction(

        product_id,
        transaction_type,
        quantity,
        transaction_date

        )

        VALUES(?,?,?,?)

        """,(product_id,
             "Stock Reduced",
             quantity,
             datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

        # Activity Log
        log_activity(cursor,
            "Inventory",
            "Stock Reduced"
        )

        conn.commit()

        print("\nStock Reduced Successfully")
        print("Remaining Stock :", new_quantity)

        if new_quantity <= product["minimum_stock"]:

            print("\n***** REORDER REQUIRED *****")

            print("Current Stock :", new_quantity)

            print("Minimum Stock :", product["minimum_stock"])

    except Exception as e:

        conn.rollback()
        print("Error :",e)

    finally:

        conn.close()

# =====================================================
# TRACK AVAILABLE QUANTITY (PHASE 3)
# =====================================================

def track_available_quantity():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))

        cursor.execute("""

        SELECT
            product_name,
            quantity,
            minimum_stock,
            status,
            expiry_date

        FROM Product

        WHERE product_id=?

        """, (product_id,))

        product = cursor.fetchone()

        if product:

            print("\n========== PRODUCT STOCK ==========")
            print("Product Name     :", product["product_name"])
            print("Available Stock  :", product["quantity"])
            print("Minimum Stock    :", product["minimum_stock"])
            print("Status           :", product["status"])
            print("Expiry Date      :", product["expiry_date"])

            if product["quantity"] <= product["minimum_stock"]:
                print("\n***** REORDER REQUIRED *****")

        else:

            print("Product Not Found")

    except Exception as e:

        print("Error :", e)

    finally:

        conn.close()


# =====================================================
# LOW STOCK ALERT (PHASE 3)
# =====================================================

def low_stock_alert():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT *

    FROM Product

    WHERE quantity<=minimum_stock

    ORDER BY quantity ASC

    """)

    rows = cursor.fetchall()

    print("\n========== LOW STOCK PRODUCTS ==========")

    if len(rows) == 0:

        print("No Low Stock Products")

    else:

        for row in rows:

            print("--------------------------------")
            print("Product       :", row["product_name"])
            print("Available     :", row["quantity"])
            print("Minimum Stock :", row["minimum_stock"])
            print("Status        :", row["status"])

    conn.close()


# =====================================================
# SEARCH PRODUCT (PHASE 3)
# =====================================================

def search_product():

    conn = get_connection()
    cursor = conn.cursor()

    keyword = input("Enter Product Name : ")

    cursor.execute("""

    SELECT *

    FROM Product

    WHERE product_name LIKE ?

    """,('%'+keyword+'%',))

    rows = cursor.fetchall()

    if len(rows)==0:

        print("No Product Found")

    else:

        print("\n========== SEARCH RESULT ==========")

        for row in rows:

            print("--------------------------------")
            print("Product ID      :",row["product_id"])
            print("Name            :",row["product_name"])
            print("Category        :",row["category"])
            print("Price           :",row["price"])
            print("Quantity        :",row["quantity"])
            print("Status          :",row["status"])
            print("Expiry Date     :",row["expiry_date"])

    conn.close()


# =====================================================
# SEARCH SUPPLIER
# =====================================================

def search_supplier():

    conn = get_connection()
    cursor = conn.cursor()

    keyword = input("Enter Supplier Name : ")

    cursor.execute("""

    SELECT *

    FROM Supplier

    WHERE supplier_name LIKE ?

    """,('%'+keyword+'%',))

    rows = cursor.fetchall()

    if len(rows)==0:

        print("No Supplier Found")

    else:

        print("\n========== SEARCH RESULT ==========")

        for row in rows:

            print("--------------------------------")
            print("Supplier ID :",row["supplier_id"])
            print("Name        :",row["supplier_name"])
            print("Phone       :",row["phone"])
            print("Email       :",row["email"])

    conn.close()


# =====================================================
# FILTER CATEGORY
# =====================================================

def filter_category():

    conn = get_connection()
    cursor = conn.cursor()

    category = input("Enter Category : ")

    cursor.execute("""

    SELECT *

    FROM Product

    WHERE category=?

    ORDER BY product_name

    """,(category,))

    rows = cursor.fetchall()

    if len(rows)==0:

        print("No Products Found")

    else:

        print("\n========== CATEGORY PRODUCTS ==========")

        for row in rows:

            print("--------------------------------")
            print("Product :",row["product_name"])
            print("Price   :",row["price"])
            print("Stock   :",row["quantity"])
            print("Status  :",row["status"])

    conn.close()


# =====================================================
# AVAILABLE STOCK
# =====================================================

def available_stock():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT *

    FROM Product

    WHERE quantity>0

    ORDER BY product_name

    """)

    rows = cursor.fetchall()

    print("\n========== AVAILABLE STOCK ==========")

    if len(rows)==0:

        print("No Products Available")

    else:

        for row in rows:

            print("--------------------------------")
            print("Product :",row["product_name"])
            print("Stock   :",row["quantity"])
            print("Status  :",row["status"])

    conn.close()


# =====================================================
# PURCHASE HISTORY (PHASE 3)
# =====================================================

def purchase_history():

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

    print("\n========== PURCHASE HISTORY ==========")

    if len(rows) == 0:

        print("No Purchase History Available")

    else:

        for row in rows:

            print("--------------------------------")
            print("Purchase ID   :", row["purchase_id"])
            print("Product       :", row["product_name"])
            print("Supplier      :", row["supplier_name"])
            print("Quantity      :", row["quantity"])
            print("Purchase Price:", row["purchase_price"])
            print("Purchase Date :", row["purchase_date"])

    conn.close()


# =====================================================
# DAILY STOCK TRANSACTIONS (PHASE 3)
# =====================================================

def daily_stock_transactions():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Inventory_Transaction.transaction_id,
        Product.product_name,
        Inventory_Transaction.transaction_type,
        Inventory_Transaction.quantity,
        Inventory_Transaction.transaction_date

    FROM Inventory_Transaction

    INNER JOIN Product

    ON Product.product_id = Inventory_Transaction.product_id

    WHERE DATE(transaction_date)=DATE('now')

    ORDER BY transaction_id DESC

    """)

    rows = cursor.fetchall()

    print("\n========== TODAY STOCK TRANSACTIONS ==========")

    if len(rows) == 0:

        print("No Transactions Found")

    else:

        for row in rows:

            print("--------------------------------")
            print("Transaction ID :", row["transaction_id"])
            print("Product        :", row["product_name"])
            print("Type           :", row["transaction_type"])
            print("Quantity       :", row["quantity"])
            print("Date           :", row["transaction_date"])

    conn.close()


# =====================================================
# PRODUCTS EXPIRING WITHIN 30 DAYS
# =====================================================

def expiring_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT
        product_name,
        expiry_date,
        quantity

    FROM Product

    WHERE DATE(expiry_date)
    BETWEEN DATE('now')
    AND DATE('now','+30 day')

    ORDER BY expiry_date

    """)

    rows = cursor.fetchall()

    print("\n========== PRODUCTS EXPIRING IN 30 DAYS ==========")

    if len(rows) == 0:

        print("No Products Near Expiry")

    else:

        for row in rows:

            print("--------------------------------")
            print("Product :", row["product_name"])
            print("Stock   :", row["quantity"])
            print("Expiry  :", row["expiry_date"])

    conn.close()


# =====================================================
# EXPIRED PRODUCTS
# =====================================================

def expired_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        product_name,
        quantity,
        expiry_date,
        status
    FROM Product
    WHERE status = 'Expired'
    """)

    rows = cursor.fetchall()

    print("\n========== EXPIRED PRODUCTS ==========")

    if len(rows) == 0:
        print("No Expired Products")
    else:
        for row in rows:
            print("--------------------------------")
            print("Product :", row["product_name"])
            print("Stock   :", row["quantity"])
            print("Expiry  :", row["expiry_date"])
            print("Status  :", row["status"])

    conn.close()

# =====================================================
# REORDER REQUIRED PRODUCTS
# =====================================================

def reorder_required():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT
        product_name,
        quantity,
        minimum_stock

    FROM Product

    WHERE quantity<=minimum_stock

    ORDER BY quantity

    """)

    rows = cursor.fetchall()

    print("\n========== REORDER REQUIRED ==========")

    if len(rows) == 0:

        print("No Products Need Reorder")

    else:

        for row in rows:

            print("--------------------------------")
            print("Product        :", row["product_name"])
            print("Current Stock  :", row["quantity"])
            print("Minimum Stock  :", row["minimum_stock"])

    conn.close()
