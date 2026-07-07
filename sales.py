from database import get_connection
from datetime import datetime
from utils import update_product_status, inventory_audit

from database import get_connection
from datetime import datetime
from utils import update_product_status, inventory_audit
from validators import validate_sales_order


# =====================================================
# SELL PRODUCT
# =====================================================

def sell_product():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))
        quantity = int(input("Enter Quantity Sold : "))
        selling_price = float(input("Enter Selling Price : "))

        if quantity <= 0:

            print("Quantity should be greater than zero.")
            return

        if selling_price <= 0:

            print("Selling Price should be greater than zero.")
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

        if product["status"] == "Expired":

            print("Cannot sell expired product.")
            return

        if product["quantity"] < quantity:

            print("Insufficient Stock")
            return

        old_quantity = product["quantity"]
        new_quantity = old_quantity - quantity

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
            "Sale"
        )

        cursor.execute("""

        INSERT INTO Sales(
            product_id,
            quantity,
            selling_price,
            sale_date
        )

        VALUES(?,?,?,?)

        """, (
            product_id,
            quantity,
            selling_price,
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
            "Sale",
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
            f"Sold {quantity} units of Product ID {product_id}",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()

        print("\nProduct Sold Successfully")
        print("Remaining Stock :", new_quantity)

    except Exception as e:

        conn.rollback()
        print("Error :", e)

    finally:

        conn.close()

# =====================================================
# MONTHLY PURCHASE SUMMARY
# =====================================================

def monthly_purchase_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        strftime('%Y-%m',purchase_date) AS month,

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

        print("No Purchase Data")

    else:

        for row in rows:

            print("--------------------------------")
            print("Month        :", row["month"])
            print("Orders       :", row["total_orders"])
            print("Quantity     :", row["total_quantity"])
            print("Amount       :", round(row["total_amount"],2))

    conn.close()


# =====================================================
# SUPPLIER WISE PURCHASE SUMMARY
# =====================================================

def supplier_purchase_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Supplier.supplier_name,

        SUM(Purchase.quantity) AS total_quantity,

        SUM(Purchase.quantity * Purchase.purchase_price) AS total_amount

    FROM Purchase

    INNER JOIN Supplier

    ON Purchase.supplier_id = Supplier.supplier_id

    GROUP BY Supplier.supplier_name

    ORDER BY total_quantity DESC

    """)

    rows = cursor.fetchall()

    print("\n========== SUPPLIER PURCHASE SUMMARY ==========")

    if len(rows) == 0:

        print("No Purchase Data")

    else:

        for row in rows:

            print("--------------------------------")
            print("Supplier :", row["supplier_name"])
            print("Quantity :", row["total_quantity"])
            print("Amount   :", round(row["total_amount"],2))

    conn.close()


# =====================================================
# MOST FREQUENTLY PURCHASED PRODUCTS
# =====================================================

def most_purchased_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Product.product_name,

        SUM(Purchase.quantity) AS total_quantity,

        COUNT(Purchase.purchase_id) AS purchase_count

    FROM Purchase

    INNER JOIN Product

    ON Purchase.product_id = Product.product_id

    GROUP BY Product.product_name

    ORDER BY total_quantity DESC

    LIMIT 10

    """)

    rows = cursor.fetchall()

    print("\n========== MOST PURCHASED PRODUCTS ==========")

    if len(rows) == 0:

        print("No Purchase Records")

    else:

        rank = 1

        for row in rows:

            print("--------------------------------")
            print("Rank           :", rank)
            print("Product        :", row["product_name"])
            print("Total Quantity :", row["total_quantity"])
            print("Purchased Times:", row["purchase_count"])

            rank += 1

    conn.close()


# =====================================================
# PURCHASE REPORT BY PRODUCT
# =====================================================

def purchase_report_by_product():

    conn = get_connection()
    cursor = conn.cursor()

    product_id = int(input("Enter Product ID : "))

    cursor.execute("""

    SELECT

        Product.product_name,

        Purchase.quantity,

        Purchase.purchase_price,

        Purchase.purchase_date,

        Supplier.supplier_name

    FROM Purchase

    INNER JOIN Product

    ON Purchase.product_id = Product.product_id

    INNER JOIN Supplier

    ON Purchase.supplier_id = Supplier.supplier_id

    WHERE Purchase.product_id=?

    ORDER BY Purchase.purchase_date DESC

    """,(product_id,))

    rows = cursor.fetchall()

    print("\n========== PRODUCT PURCHASE REPORT ==========")

    if len(rows) == 0:

        print("No Purchase History")

    else:

        for row in rows:

            print("--------------------------------")
            print("Product   :", row["product_name"])
            print("Supplier  :", row["supplier_name"])
            print("Quantity  :", row["quantity"])
            print("Price     :", row["purchase_price"])
            print("Date      :", row["purchase_date"])

    conn.close()

# =====================================================
# VIEW SALES HISTORY (PHASE 3)
# =====================================================

def view_sales_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Sales.sale_id,
        Product.product_name,
        Sales.quantity,
        Sales.selling_price,
        (Sales.quantity * Sales.selling_price) AS total_amount,
        Sales.sale_date

    FROM Sales

    INNER JOIN Product

    ON Sales.product_id = Product.product_id

    ORDER BY Sales.sale_date DESC

    """)

    rows = cursor.fetchall()

    print("\n================ SALES HISTORY ================")

    if len(rows) == 0:

        print("No Sales History")

    else:

        for row in rows:

            print("--------------------------------------")
            print("Sale ID       :", row["sale_id"])
            print("Product       :", row["product_name"])
            print("Quantity Sold :", row["quantity"])
            print("Selling Price :", row["selling_price"])
            print("Total Amount  :", row["total_amount"])
            print("Sale Date     :", row["sale_date"])

    conn.close()


# =====================================================
# HIGHEST SELLING PRODUCT
# =====================================================

def highest_selling_product():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Product.product_name,

        SUM(Sales.quantity) AS total_sold

    FROM Sales

    INNER JOIN Product

    ON Sales.product_id = Product.product_id

    GROUP BY Product.product_name

    ORDER BY total_sold DESC

    LIMIT 1

    """)

    row = cursor.fetchone()

    print("\n========== HIGHEST SELLING PRODUCT ==========")

    if row:

        print("Product :", row["product_name"])
        print("Total Sold :", row["total_sold"])

    else:

        print("No Sales Available")

    conn.close()


# =====================================================
# LOWEST SELLING PRODUCT
# =====================================================

def lowest_selling_product():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Product.product_name,

        SUM(Sales.quantity) AS total_sold

    FROM Sales

    INNER JOIN Product

    ON Sales.product_id = Product.product_id

    GROUP BY Product.product_name

    ORDER BY total_sold ASC

    LIMIT 1

    """)

    row = cursor.fetchone()

    print("\n========== LOWEST SELLING PRODUCT ==========")

    if row:

        print("Product :", row["product_name"])
        print("Total Sold :", row["total_sold"])

    else:

        print("No Sales Available")

    conn.close()


# =====================================================
# MONTHLY SALES SUMMARY
# =====================================================

def monthly_sales_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        strftime('%Y-%m', sale_date) AS month,

        SUM(quantity) AS total_quantity,

        SUM(quantity * selling_price) AS total_sales

    FROM Sales

    GROUP BY month

    ORDER BY month DESC

    """)

    rows = cursor.fetchall()

    print("\n========== MONTHLY SALES SUMMARY ==========")

    if len(rows) == 0:

        print("No Sales Records")

    else:

        for row in rows:

            print("--------------------------------")
            print("Month       :", row["month"])
            print("Units Sold  :", row["total_quantity"])
            print("Revenue     :", round(row["total_sales"],2))

    conn.close()


# =====================================================
# DAILY SALES SUMMARY
# =====================================================

def daily_sales_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        DATE(sale_date) AS sales_day,

        SUM(quantity) AS total_quantity,

        SUM(quantity * selling_price) AS total_sales

    FROM Sales

    GROUP BY sales_day

    ORDER BY sales_day DESC

    """)

    rows = cursor.fetchall()

    print("\n========== DAILY SALES SUMMARY ==========")

    if len(rows) == 0:

        print("No Sales Records")

    else:

        for row in rows:

            print("--------------------------------")
            print("Date       :", row["sales_day"])
            print("Units Sold :", row["total_quantity"])
            print("Revenue    :", round(row["total_sales"],2))

    conn.close()


# =====================================================
# CATEGORY-WISE SALES SUMMARY
# =====================================================

def category_wise_sales_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Product.category,

        SUM(Sales.quantity) AS total_quantity,

        SUM(Sales.quantity * Sales.selling_price) AS total_sales

    FROM Sales

    INNER JOIN Product

    ON Sales.product_id = Product.product_id

    GROUP BY Product.category

    ORDER BY total_sales DESC

    """)

    rows = cursor.fetchall()

    print("\n========== CATEGORY-WISE SALES SUMMARY ==========")

    if len(rows) == 0:

        print("No Sales Records")

    else:

        for row in rows:

            print("--------------------------------")
            print("Category   :", row["category"])
            print("Units Sold :", row["total_quantity"])
            print("Revenue    :", round(row["total_sales"],2))

    conn.close()

# =====================================================
# VIEW SALES HISTORY
# =====================================================

def view_sales_history():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Sales.sale_id,

        Product.product_name,

        Sales.quantity,

        Sales.selling_price,

        (Sales.quantity * Sales.selling_price) AS total_amount,

        Sales.sale_date

    FROM Sales

    INNER JOIN Product

    ON Sales.product_id = Product.product_id

    ORDER BY Sales.sale_date DESC

    """)

    rows = cursor.fetchall()

    print("\n================ SALES HISTORY ================")

    if len(rows) == 0:

        print("No Sales History")

    else:

        for row in rows:

            print("----------------------------------------")
            print("Sale ID        :", row["sale_id"])
            print("Product        :", row["product_name"])
            print("Quantity Sold  :", row["quantity"])
            print("Selling Price  :", row["selling_price"])
            print("Total Amount   :", row["total_amount"])
            print("Sale Date      :", row["sale_date"])

    conn.close()


# =====================================================
# HIGHEST SELLING PRODUCT
# =====================================================

def highest_selling_product():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Product.product_name,

        SUM(Sales.quantity) AS total_sold

    FROM Sales

    INNER JOIN Product

    ON Sales.product_id = Product.product_id

    GROUP BY Product.product_name

    ORDER BY total_sold DESC

    LIMIT 1

    """)

    row = cursor.fetchone()

    print("\n========== HIGHEST SELLING PRODUCT ==========")

    if row:

        print("Product    :", row["product_name"])
        print("Units Sold :", row["total_sold"])

    else:

        print("No Sales Records")

    conn.close()


# =====================================================
# LOWEST SELLING PRODUCT
# =====================================================

def lowest_selling_product():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Product.product_name,

        SUM(Sales.quantity) AS total_sold

    FROM Sales

    INNER JOIN Product

    ON Sales.product_id = Product.product_id

    GROUP BY Product.product_name

    ORDER BY total_sold ASC

    LIMIT 1

    """)

    row = cursor.fetchone()

    print("\n========== LOWEST SELLING PRODUCT ==========")

    if row:

        print("Product    :", row["product_name"])
        print("Units Sold :", row["total_sold"])

    else:

        print("No Sales Records")

    conn.close()

# =====================================================
# MONTHLY SALES SUMMARY
# =====================================================

def monthly_sales_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        strftime('%Y-%m', sale_date) AS month,

        COUNT(*) AS total_orders,

        SUM(quantity) AS total_quantity,

        SUM(quantity * selling_price) AS total_sales

    FROM Sales

    GROUP BY month

    ORDER BY month DESC

    """)

    rows = cursor.fetchall()

    print("\n========== MONTHLY SALES SUMMARY ==========")

    if len(rows) == 0:

        print("No Sales Records")

    else:

        for row in rows:

            print("--------------------------------")
            print("Month        :", row["month"])
            print("Orders       :", row["total_orders"])
            print("Units Sold   :", row["total_quantity"])
            print("Revenue      :", round(row["total_sales"], 2))

    conn.close()


# =====================================================
# DAILY SALES SUMMARY
# =====================================================

def daily_sales_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        DATE(sale_date) AS sales_day,

        COUNT(*) AS total_orders,

        SUM(quantity) AS total_quantity,

        SUM(quantity * selling_price) AS total_sales

    FROM Sales

    GROUP BY sales_day

    ORDER BY sales_day DESC

    """)

    rows = cursor.fetchall()

    print("\n========== DAILY SALES SUMMARY ==========")

    if len(rows) == 0:

        print("No Sales Records")

    else:

        for row in rows:

            print("--------------------------------")
            print("Date         :", row["sales_day"])
            print("Orders       :", row["total_orders"])
            print("Units Sold   :", row["total_quantity"])
            print("Revenue      :", round(row["total_sales"], 2))

    conn.close()


# =====================================================
# CATEGORY WISE SALES SUMMARY
# =====================================================

def category_wise_sales_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Product.category,

        COUNT(Sales.sale_id) AS total_orders,

        SUM(Sales.quantity) AS total_quantity,

        SUM(Sales.quantity * Sales.selling_price) AS total_sales

    FROM Sales

    INNER JOIN Product

    ON Sales.product_id = Product.product_id

    GROUP BY Product.category

    ORDER BY total_sales DESC

    """)

    rows = cursor.fetchall()

    print("\n========== CATEGORY WISE SALES SUMMARY ==========")

    if len(rows) == 0:

        print("No Sales Records")

    else:

        for row in rows:

            print("--------------------------------")
            print("Category     :", row["category"])
            print("Orders       :", row["total_orders"])
            print("Units Sold   :", row["total_quantity"])
            print("Revenue      :", round(row["total_sales"], 2))

    conn.close()

# =====================================================
# CREATE SALES ORDER (PHASE 5)
# =====================================================

from database import get_connection
from datetime import datetime

def create_sales_order():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        customer_name = input("Enter Customer Name : ")

        product_id = int(input("Enter Product ID : "))

        quantity = int(input("Enter Quantity : "))

        order_date = datetime.now().strftime("%Y-%m-%d")

        if quantity <= 0:

            print("Quantity should be greater than zero.")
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

        is_valid, message = validate_sales_order(
        product_id,
        customer_name,
        quantity
    )

        if not is_valid:
            print(message)
            return

        cursor.execute("""

        INSERT INTO Sales_Order(

            customer_name,
            product_id,
            quantity,
            order_date,
            order_status

        )

        VALUES(?,?,?,?,?)

        """, (

            customer_name,
            product_id,
            quantity,
            order_date,
            "Pending"

        ))

        conn.commit()

        print("\n===================================")
        print("Sales Order Created Successfully")
        print("===================================")

    except Exception as e:

        conn.rollback()
        print("Error :", e)

    finally:

        conn.close()

# =====================================================
# VIEW SALES ORDERS (PHASE 5)
# =====================================================

def view_sales_orders():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""

        SELECT

            so.sales_order_id,
            so.customer_name,
            p.product_name,
            so.quantity,
            so.order_date,
            so.order_status

        FROM Sales_Order so

        INNER JOIN Product p

        ON so.product_id = p.product_id

        ORDER BY so.sales_order_id DESC

        """)

        rows = cursor.fetchall()

        print("\n============= SALES ORDERS =============")

        if len(rows) == 0:

            print("No Sales Orders Found")

        else:

            for row in rows:

                print("--------------------------------------")
                print("Sales Order ID :", row["sales_order_id"])
                print("Customer Name  :", row["customer_name"])
                print("Product Name   :", row["product_name"])
                print("Quantity       :", row["quantity"])
                print("Order Date     :", row["order_date"])
                print("Order Status   :", row["order_status"])

    except Exception as e:

        print("Error :", e)

    finally:

        conn.close()


# =====================================================
# UPDATE SALES ORDER STATUS (PHASE 5)
# =====================================================

from utils import update_product_status, inventory_audit
from datetime import datetime

def update_sales_order_status():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        sales_order_id = int(input("Enter Sales Order ID : "))

        cursor.execute("""

        SELECT *

        FROM Sales_Order

        WHERE sales_order_id=?

        """, (sales_order_id,))

        order = cursor.fetchone()

        if order is None:

            print("Sales Order Not Found")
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

        # Reduce stock only when Delivered
        if status == "Delivered":

            cursor.execute("""

            SELECT *

            FROM Product

            WHERE product_id=?

            """, (order["product_id"],))

            product = cursor.fetchone()

            if product is None:

                print("Product Not Found")
                return

            if product["quantity"] < order["quantity"]:

                print("Insufficient Stock")
                return

            old_quantity = product["quantity"]
            new_quantity = old_quantity - order["quantity"]

            cursor.execute("""

            UPDATE Product

            SET quantity=?

            WHERE product_id=?

            """, (new_quantity, order["product_id"]))

            update_product_status(cursor,
                                  order["product_id"])

            inventory_audit(
                cursor,
                order["product_id"],
                old_quantity,
                new_quantity,
                "Sales Order Delivered"
            )

            # Product Movement
            cursor.execute("""

            INSERT INTO Product_Movement(

                product_id,
                movement_type,
                quantity,
                movement_date,
                remarks

            )

            VALUES(?,?,?,?,?)

            """, (

                order["product_id"],
                "Sale",
                order["quantity"],
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Sales Order Delivered"

            ))

            # Inventory Transaction
            cursor.execute("""

            INSERT INTO Inventory_Transaction(

                product_id,
                transaction_type,
                quantity,
                transaction_date

            )

            VALUES(?,?,?,?)

            """, (

                order["product_id"],
                "Sale",
                order["quantity"],
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            ))

        cursor.execute("""

        UPDATE Sales_Order

        SET order_status=?

        WHERE sales_order_id=?

        """, (status, sales_order_id))

        conn.commit()

        print("\n===================================")
        print("Sales Order Updated Successfully")
        print("Current Status :", status)
        print("===================================")

    except Exception as e:

        conn.rollback()
        print("Error :", e)

    finally:

        conn.close()