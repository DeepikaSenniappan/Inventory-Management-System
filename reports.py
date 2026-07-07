from database import get_connection



# =====================================================
# INVENTORY DASHBOARD
# =====================================================

def inventory_dashboard():

    conn = get_connection()
    cursor = conn.cursor()

    print("\n==========================================")
    print("          INVENTORY DASHBOARD")
    print("==========================================")

    cursor.execute("SELECT COUNT(*) total FROM Product")
    total_products = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) total FROM Supplier")
    total_suppliers = cursor.fetchone()["total"]

    cursor.execute("SELECT IFNULL(SUM(quantity),0) stock FROM Product")
    total_stock = cursor.fetchone()["stock"]

    cursor.execute("""

    SELECT COUNT(*) total

    FROM Product

    WHERE quantity<=minimum_stock

    AND quantity>0

    """)

    low_stock = cursor.fetchone()["total"]

    cursor.execute("""

    SELECT COUNT(*) total

    FROM Product

    WHERE quantity=0

    """)

    out_stock = cursor.fetchone()["total"]

    cursor.execute("""

    SELECT COUNT(*) total

    FROM Purchase

    """)

    total_purchase = cursor.fetchone()["total"]

    cursor.execute("""

    SELECT COUNT(*) total

    FROM Sales

    """)

    total_sales = cursor.fetchone()["total"]

    print("Total Products              :", total_products)
    print("Total Suppliers             :", total_suppliers)
    print("Available Stock             :", total_stock)
    print("Low Stock Products          :", low_stock)
    print("Out Of Stock Products       :", out_stock)
    print("Purchase Transactions       :", total_purchase)
    print("Sales Transactions          :", total_sales)

    conn.close()


# =====================================================
# TOTAL PRODUCTS
# =====================================================

def total_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT COUNT(*) total

    FROM Product

    """)

    row = cursor.fetchone()

    print("\n========== TOTAL PRODUCTS ==========")
    print("Total Products :", row["total"])

    conn.close()


# =====================================================
# LOW STOCK PRODUCTS
# =====================================================

def low_stock_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        product_name,

        quantity,

        minimum_stock,

        status

    FROM Product

    WHERE quantity<=minimum_stock

    ORDER BY quantity

    """)

    rows = cursor.fetchall()

    print("\n========== LOW STOCK PRODUCTS ==========")

    if len(rows)==0:

        print("No Low Stock Products")

    else:

        for row in rows:

            print("--------------------------------")
            print("Product :",row["product_name"])
            print("Stock :",row["quantity"])
            print("Minimum :",row["minimum_stock"])
            print("Status :",row["status"])

    conn.close()


# =====================================================
# PRODUCT STOCK SUMMARY
# =====================================================

def product_stock_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        product_name,

        quantity,

        status

    FROM Product

    ORDER BY product_name

    """)

    rows = cursor.fetchall()

    print("\n========== PRODUCT STOCK SUMMARY ==========")

    if len(rows)==0:

        print("No Products")

    else:

        for row in rows:

            print("--------------------------------")
            print("Product :",row["product_name"])
            print("Quantity :",row["quantity"])
            print("Status :",row["status"])

    conn.close()
# =====================================================
# SUPPLIER WISE PRODUCTS
# =====================================================

def supplier_wise_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Supplier.supplier_name,

        Product.product_name,

        Product.quantity

    FROM Product

    INNER JOIN Supplier

    ON Product.supplier_id = Supplier.supplier_id

    ORDER BY Supplier.supplier_name

    """)

    rows = cursor.fetchall()

    print("\n========== SUPPLIER WISE PRODUCTS ==========")

    if len(rows) == 0:

        print("No Records Found")

    else:

        for row in rows:

            print("--------------------------------")
            print("Supplier :", row["supplier_name"])
            print("Product  :", row["product_name"])
            print("Stock    :", row["quantity"])

    conn.close()


# =====================================================
# TOP 5 SELLING PRODUCTS
# =====================================================

def top_selling_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Product.product_name,

        SUM(Sales.quantity) AS total_sold

    FROM Sales

    INNER JOIN Product

    ON Product.product_id = Sales.product_id

    GROUP BY Product.product_name

    ORDER BY total_sold DESC

    LIMIT 5

    """)

    rows = cursor.fetchall()

    print("\n========== TOP 5 SELLING PRODUCTS ==========")

    if len(rows) == 0:

        print("No Sales Records")

    else:

        rank = 1

        for row in rows:

            print("--------------------------------")
            print("Rank :", rank)
            print("Product :", row["product_name"])
            print("Sold :", row["total_sold"])

            rank += 1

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
        print("Units Sold :", row["total_sold"])

    else:

        print("No Sales Data")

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
        print("Units Sold :", row["total_sold"])

    else:

        print("No Sales Data")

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
            print("Month :", row["month"])
            print("Units Sold :", row["total_quantity"])
            print("Revenue :", round(row["total_sales"], 2))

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
            print("Date :", row["sales_day"])
            print("Units Sold :", row["total_quantity"])
            print("Revenue :", round(row["total_sales"], 2))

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

        SUM(Sales.quantity) AS total_quantity,

        SUM(Sales.quantity * Sales.selling_price) AS total_sales

    FROM Sales

    INNER JOIN Product

    ON Product.product_id = Sales.product_id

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
            print("Category :", row["category"])
            print("Units Sold :", row["total_quantity"])
            print("Revenue :", round(row["total_sales"], 2))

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
            print("Month :", row["month"])
            print("Quantity :", row["total_quantity"])
            print("Amount :", round(row["total_amount"],2))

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

        SUM(Purchase.quantity) total_quantity,

        SUM(Purchase.quantity * Purchase.purchase_price) total_amount

    FROM Purchase

    INNER JOIN Supplier

    ON Supplier.supplier_id = Purchase.supplier_id

    GROUP BY Supplier.supplier_name

    ORDER BY total_quantity DESC

    """)

    rows = cursor.fetchall()

    print("\n========== SUPPLIER PURCHASE SUMMARY ==========")

    if len(rows) == 0:

        print("No Purchase Records")

    else:

        for row in rows:

            print("--------------------------------")
            print("Supplier :", row["supplier_name"])
            print("Quantity :", row["total_quantity"])
            print("Amount :", round(row["total_amount"],2))

    conn.close()


# =====================================================
# MOST PURCHASED PRODUCTS
# =====================================================

def most_purchased_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Product.product_name,

        SUM(Purchase.quantity) total_quantity

    FROM Purchase

    INNER JOIN Product

    ON Product.product_id = Purchase.product_id

    GROUP BY Product.product_name

    ORDER BY total_quantity DESC

    LIMIT 10

    """)

    rows = cursor.fetchall()

    print("\n========== MOST PURCHASED PRODUCTS ==========")

    if len(rows) == 0:

        print("No Purchase Records")

    else:

        for row in rows:

            print("--------------------------------")
            print("Product :", row["product_name"])
            print("Purchased :", row["total_quantity"])

    conn.close()


# =====================================================
# PRODUCTS NEAR EXPIRY
# =====================================================

def products_near_expiry():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        product_name,

        quantity,

        expiry_date

    FROM Product

    WHERE DATE(expiry_date)

    BETWEEN DATE('now')

    AND DATE('now','+30 day')

    ORDER BY expiry_date

    """)

    rows = cursor.fetchall()

    print("\n========== PRODUCTS NEAR EXPIRY ==========")

    if len(rows) == 0:

        print("No Products Near Expiry")

    else:

        for row in rows:

            print("--------------------------------")
            print("Product :", row["product_name"])
            print("Stock :", row["quantity"])
            print("Expiry :", row["expiry_date"])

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
        WHERE status='Expired'
            """)
    rows = cursor.fetchall()

    print("\n========== EXPIRED PRODUCTS ==========")

    if len(rows) == 0:

        print("No Expired Products")

    else:

        for row in rows:

            print("--------------------------------")
            print("Product :", row["product_name"])
            print("Stock :", row["quantity"])
            print("Expired On :", row["expiry_date"])

    conn.close()


# =====================================================
# REORDER REQUIRED PRODUCTS
# =====================================================

def reorder_required_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        product_name,

        quantity,

        minimum_stock

    FROM Product

    WHERE quantity <= minimum_stock

    ORDER BY quantity

    """)

    rows = cursor.fetchall()

    print("\n========== REORDER REQUIRED ==========")

    if len(rows) == 0:

        print("No Reorder Required")

    else:

        for row in rows:

            print("--------------------------------")
            print("Product :", row["product_name"])
            print("Current Stock :", row["quantity"])
            print("Minimum Stock :", row["minimum_stock"])

    conn.close()


# =====================================================
# PRODUCT STATUS SUMMARY
# =====================================================

def product_status_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        status,

        COUNT(*) total

    FROM Product

    GROUP BY status

    """)

    rows = cursor.fetchall()

    print("\n========== PRODUCT STATUS ==========")

    for row in rows:

        print(row["status"], ":", row["total"])

    conn.close()


# =====================================================
# MONTHLY INVENTORY MOVEMENT
# =====================================================

def monthly_inventory_movement():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        strftime('%Y-%m',transaction_date) month,

        COUNT(*) total_transactions

    FROM Inventory_Transaction

    GROUP BY month

    ORDER BY month DESC

    """)

    rows = cursor.fetchall()

    print("\n========== MONTHLY INVENTORY MOVEMENT ==========")

    if len(rows) == 0:

        print("No Transactions")

    else:

        for row in rows:

            print("--------------------------------")
            print("Month :", row["month"])
            print("Transactions :", row["total_transactions"])

    conn.close()




# ==========================================================
# SUPPLIER PURCHASE HISTORY
# ==========================================================

def supplier_purchase_history():

    conn = get_connection()
    cursor = conn.cursor()

    supplier_id = input("Enter Supplier ID : ")

    cursor.execute("""

    SELECT

        s.supplier_name,

        COUNT(p.purchase_id) AS total_purchases,

        MAX(p.purchase_date) AS last_purchase,

        COUNT(DISTINCT p.product_id) AS products_supplied

    FROM Supplier s

    LEFT JOIN Purchase p

    ON s.supplier_id = p.supplier_id

    WHERE s.supplier_id = ?

    GROUP BY s.supplier_id

    """, (supplier_id,))

    summary = cursor.fetchone()

    if summary is None:
        print("Supplier Not Found.")
        conn.close()
        return

    print("\n========== SUPPLIER SUMMARY ==========")
    print("Supplier Name        :", summary["supplier_name"])
    print("Total Purchases      :", summary["total_purchases"])
    print("Last Purchase Date   :", summary["last_purchase"])
    print("Products Supplied    :", summary["products_supplied"])

    print("\n========== PURCHASE HISTORY ==========")

    cursor.execute("""

    SELECT

        Purchase.purchase_id,
        Product.product_name,
        Purchase.quantity,
        Purchase.purchase_price,
        Purchase.purchase_date

    FROM Purchase

    JOIN Product
    ON Purchase.product_id = Product.product_id

    WHERE Purchase.supplier_id = ?

    ORDER BY Purchase.purchase_date DESC

    """, (supplier_id,))

    history = cursor.fetchall()

    if not history:
        print("No Purchase History Found.")
    else:
        for row in history:
            print("--------------------------------")
            print("Purchase ID    :", row["purchase_id"])
            print("Product        :", row["product_name"])
            print("Quantity       :", row["quantity"])
            print("Purchase Price :", row["purchase_price"])
            print("Purchase Date  :", row["purchase_date"])

    conn.close()

def warehouse_inventory_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        w.warehouse_name,
        p.product_name,
        pw.quantity

    FROM Product_Warehouse pw

    JOIN Warehouse w
    ON pw.warehouse_id = w.warehouse_id

    JOIN Product p
    ON pw.product_id = p.product_id

    ORDER BY w.warehouse_name

    """)

    rows = cursor.fetchall()

    print("\n========== WAREHOUSE INVENTORY ==========")

    if not rows:
        print("No Records Found.")
    else:
        for row in rows:
            print("--------------------------------")
            print("Warehouse :", row["warehouse_name"])
            print("Product   :", row["product_name"])
            print("Quantity  :", row["quantity"])

    conn.close()

def category_stock_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        category,
        SUM(quantity) AS total_stock

    FROM Product

    GROUP BY category

    """)

    rows = cursor.fetchall()

    print("\n========== CATEGORY STOCK ==========")

    for row in rows:

        print("--------------------------------")
        print("Category :", row["category"])
        print("Stock    :", row["total_stock"])

    conn.close()

def supplier_purchase_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Supplier.supplier_name,

        SUM(Purchase.quantity) AS total_quantity

    FROM Purchase

    JOIN Supplier

    ON Purchase.supplier_id = Supplier.supplier_id

    GROUP BY Supplier.supplier_id

    """)

    rows = cursor.fetchall()

    print("\n========== SUPPLIER PURCHASE REPORT ==========")

    for row in rows:

        print("--------------------------------")
        print("Supplier :", row["supplier_name"])
        print("Purchased:", row["total_quantity"])

    conn.close()

def return_summary_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Product.product_name,

        SUM(Product_Return.quantity) AS returned

    FROM Product_Return

    JOIN Product

    ON Product.product_id = Product_Return.product_id

    GROUP BY Product.product_id

    """)

    rows = cursor.fetchall()

    print("\n========== PRODUCT RETURN SUMMARY ==========")

    for row in rows:

        print("--------------------------------")
        print("Product :", row["product_name"])
        print("Returned:", row["returned"])

    conn.close()
def daily_inventory_transactions():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT *

    FROM Inventory_Transaction

    ORDER BY transaction_date DESC

    """)

    rows = cursor.fetchall()

    print("\n========== DAILY INVENTORY TRANSACTIONS ==========")

    for row in rows:

        print("--------------------------------")
        print("Transaction ID :", row["transaction_id"])
        print("Product ID     :", row["product_id"])
        print("Type           :", row["transaction_type"])
        print("Quantity       :", row["quantity"])
        print("Date           :", row["transaction_date"])

    conn.close()

def low_stock_alert_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT product_id,
           product_name,
           quantity,
           minimum_stock
    FROM Product
    WHERE quantity <= minimum_stock
      AND quantity > 0

    """)

    rows = cursor.fetchall()

    print("\n========== LOW STOCK PRODUCTS ==========")

    if not rows:
        print("No Low Stock Products.")
    else:
        for row in rows:
            print("--------------------------------")
            print("Product ID      :", row["product_id"])
            print("Product Name    :", row["product_name"])
            print("Available Stock :", row["quantity"])
            print("Minimum Stock   :", row["minimum_stock"])

    conn.close()

def out_of_stock_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT product_id,
           product_name
    FROM Product
    WHERE quantity = 0

    """)

    rows = cursor.fetchall()

    print("\n========== OUT OF STOCK ==========")

    if not rows:
        print("No Out of Stock Products.")
    else:
        for row in rows:
            print("--------------------------------")
            print("Product ID   :", row["product_id"])
            print("Product Name :", row["product_name"])

    conn.close()

def reorder_alert_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT product_name,
           quantity,
           minimum_stock
    FROM Product
    WHERE quantity <= minimum_stock

    """)

    rows = cursor.fetchall()

    print("\n========== REORDER REQUIRED ==========")

    if not rows:
        print("No Products Require Reorder.")
    else:
        for row in rows:
            print("--------------------------------")
            print("Product :", row["product_name"])
            print("Stock   :", row["quantity"])
            print("Minimum :", row["minimum_stock"])

    conn.close()

def recently_added_products():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT product_id,
           product_name,
           manufacturing_date
    FROM Product
    ORDER BY product_id DESC
    LIMIT 5

    """)

    rows = cursor.fetchall()

    print("\n========== RECENTLY ADDED PRODUCTS ==========")

    if not rows:
        print("No Products Found.")
    else:
        for row in rows:
            print("--------------------------------")
            print("Product ID :", row["product_id"])
            print("Product    :", row["product_name"])
            print("MFG Date   :", row["manufacturing_date"])

    conn.close()

# ==========================================================
# WAREHOUSE-WISE PRODUCT COUNT
# ==========================================================

def warehouse_product_count():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Warehouse.warehouse_name,

        COUNT(Product_Warehouse.product_id) AS total_products

    FROM Warehouse

    LEFT JOIN Product_Warehouse

    ON Warehouse.warehouse_id = Product_Warehouse.warehouse_id

    GROUP BY Warehouse.warehouse_id

    ORDER BY Warehouse.warehouse_name

    """)

    rows = cursor.fetchall()

    print("\n========== WAREHOUSE PRODUCT COUNT ==========")

    if len(rows) == 0:

        print("No Records Found.")

    else:

        for row in rows:

            print("--------------------------------")
            print("Warehouse :", row["warehouse_name"])
            print("Products  :", row["total_products"])

    conn.close()
# ==========================================================
# MAXIMUM STOCK PRODUCT
# ==========================================================

def maximum_stock_product():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        product_name,

        quantity

    FROM Product

    WHERE quantity=(SELECT MAX(quantity) FROM Product)

    """)

    rows = cursor.fetchall()

    print("\n========== MAXIMUM STOCK PRODUCT ==========")

    for row in rows:

        print("--------------------------------")
        print("Product :", row["product_name"])
        print("Stock   :", row["quantity"])

    conn.close()

# ==========================================================
# MINIMUM STOCK PRODUCT
# ==========================================================

def minimum_stock_product():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        product_name,

        quantity

    FROM Product

    WHERE quantity=(SELECT MIN(quantity) FROM Product)

    """)

    rows = cursor.fetchall()

    print("\n========== MINIMUM STOCK PRODUCT ==========")

    for row in rows:

        print("--------------------------------")
        print("Product :", row["product_name"])
        print("Stock   :", row["quantity"])

    conn.close()

# ==========================================================
# TOP 5 SUPPLIERS BY PURCHASE COUNT
# ==========================================================

def top5_suppliers():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Supplier.supplier_name,

        COUNT(Purchase.purchase_id) AS purchase_count

    FROM Purchase

    JOIN Supplier

    ON Purchase.supplier_id = Supplier.supplier_id

    GROUP BY Supplier.supplier_id

    ORDER BY purchase_count DESC

    LIMIT 5

    """)

    rows = cursor.fetchall()

    print("\n========== TOP 5 SUPPLIERS ==========")

    if len(rows) == 0:

        print("No Records Found.")

    else:

        for row in rows:

            print("--------------------------------")
            print("Supplier       :", row["supplier_name"])
            print("Purchase Count :", row["purchase_count"])

    conn.close()
# ==========================================================
# MONTHLY PRODUCT RETURN REPORT
# ==========================================================

def monthly_return_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        strftime('%Y-%m', return_date) AS month,

        COUNT(return_id) AS total_returns,

        SUM(quantity) AS total_quantity

    FROM Product_Return

    GROUP BY month

    ORDER BY month DESC

    """)

    rows = cursor.fetchall()

    print("\n========== MONTHLY RETURN REPORT ==========")

    if len(rows) == 0:

        print("No Return Records Found.")

    else:

        for row in rows:

            print("--------------------------------")
            print("Month           :", row["month"])
            print("Total Returns   :", row["total_returns"])
            print("Returned Qty    :", row["total_quantity"])

    conn.close()

# ==========================================================
# INVENTORY MOVEMENT REPORT
# ==========================================================

def inventory_movement_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        Product.product_name,

        Inventory_Transaction.transaction_type,

        Inventory_Transaction.quantity,

        Inventory_Transaction.transaction_date

    FROM Inventory_Transaction

    JOIN Product

    ON Product.product_id = Inventory_Transaction.product_id

    ORDER BY Inventory_Transaction.transaction_date DESC

    """)

    rows = cursor.fetchall()

    print("\n========== INVENTORY MOVEMENT REPORT ==========")

    if len(rows) == 0:

        print("No Transactions Found.")

    else:

        for row in rows:

            print("--------------------------------")
            print("Product :", row["product_name"])
            print("Type    :", row["transaction_type"])
            print("Qty     :", row["quantity"])
            print("Date    :", row["transaction_date"])

    conn.close()

from database import get_connection

# =====================================================
# PRODUCT WISE INVENTORY VALUE REPORT (PHASE 5)
# =====================================================

def product_inventory_value_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        product_id,
        product_name,
        category,
        quantity,
        price,
        (quantity * price) AS inventory_value

    FROM Product

    ORDER BY inventory_value DESC

    """)

    rows = cursor.fetchall()

    print("\n========== PRODUCT INVENTORY VALUE REPORT ==========")

    if len(rows) == 0:

        print("No Products Available")

    else:

        for row in rows:

            print("--------------------------------------------")
            print("Product ID      :", row["product_id"])
            print("Product Name    :", row["product_name"])
            print("Category        :", row["category"])
            print("Quantity        :", row["quantity"])
            print("Price           :", row["price"])
            print("Inventory Value :", round(row["inventory_value"], 2))

    conn.close()
# =====================================================
# CATEGORY WISE INVENTORY VALUE REPORT (PHASE 5)
# =====================================================

def category_inventory_value_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        category,

        COUNT(product_id) AS total_products,

        SUM(quantity) AS total_quantity,

        SUM(quantity * price) AS total_inventory_value

    FROM Product

    GROUP BY category

    ORDER BY total_inventory_value DESC

    """)

    rows = cursor.fetchall()

    print("\n========== CATEGORY INVENTORY VALUE REPORT ==========")

    if len(rows) == 0:

        print("No Categories Available")

    else:

        for row in rows:

            print("------------------------------------------")
            print("Category             :", row["category"])
            print("Total Products       :", row["total_products"])
            print("Total Quantity       :", row["total_quantity"])
            print("Inventory Value      :", round(row["total_inventory_value"], 2))

    conn.close()

# =====================================================
# TOTAL INVENTORY VALUE REPORT (PHASE 5)
# =====================================================

def total_inventory_value_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        COUNT(product_id) AS total_products,

        SUM(quantity) AS total_stock,

        SUM(quantity * price) AS total_inventory_value

    FROM Product

    """)

    row = cursor.fetchone()

    print("\n========== TOTAL INVENTORY VALUE ==========")

    print("Total Products        :", row["total_products"] or 0)
    print("Total Available Stock :", row["total_stock"] or 0)
    print("Total Inventory Value :", round(row["total_inventory_value"] or 0, 2))

    conn.close()

# =====================================================
# HIGHEST VALUE PRODUCTS REPORT (PHASE 5)
# =====================================================

def highest_value_products_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        product_id,
        product_name,
        category,
        quantity,
        price,
        (quantity * price) AS inventory_value

    FROM Product

    ORDER BY inventory_value DESC

    LIMIT 5

    """)

    rows = cursor.fetchall()

    print("\n========== TOP 5 HIGHEST VALUE PRODUCTS ==========")

    if len(rows) == 0:

        print("No Products Available")

    else:

        for row in rows:

            print("--------------------------------------")
            print("Product ID      :", row["product_id"])
            print("Product Name    :", row["product_name"])
            print("Category        :", row["category"])
            print("Quantity        :", row["quantity"])
            print("Price           :", row["price"])
            print("Inventory Value :", round(row["inventory_value"], 2))

    conn.close()


# =====================================================
# LOWEST VALUE PRODUCTS REPORT (PHASE 5)
# =====================================================

def lowest_value_products_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        product_id,
        product_name,
        category,
        quantity,
        price,
        (quantity * price) AS inventory_value

    FROM Product

    ORDER BY inventory_value ASC

    LIMIT 5

    """)

    rows = cursor.fetchall()

    print("\n========== TOP 5 LOWEST VALUE PRODUCTS ==========")

    if len(rows) == 0:

        print("No Products Available")

    else:

        for row in rows:

            print("--------------------------------------")
            print("Product ID      :", row["product_id"])
            print("Product Name    :", row["product_name"])
            print("Category        :", row["category"])
            print("Quantity        :", row["quantity"])
            print("Price           :", row["price"])
            print("Inventory Value :", round(row["inventory_value"], 2))

    conn.close()

# =====================================================
# TOTAL ORDERS PER SUPPLIER (PHASE 5)
# =====================================================

def total_orders_per_supplier():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        s.supplier_id,
        s.supplier_name,
        COUNT(po.purchase_order_id) AS total_orders

    FROM Supplier s

    LEFT JOIN Purchase_Order po

    ON s.supplier_id = po.supplier_id

    GROUP BY s.supplier_id, s.supplier_name

    ORDER BY total_orders DESC

    """)

    rows = cursor.fetchall()

    print("\n========== TOTAL ORDERS PER SUPPLIER ==========")

    if len(rows) == 0:

        print("No Supplier Records Found")

    else:

        for row in rows:

            print("--------------------------------------")
            print("Supplier ID   :", row["supplier_id"])
            print("Supplier Name :", row["supplier_name"])
            print("Total Orders  :", row["total_orders"])

    conn.close()

# =====================================================
# SUPPLIER ORDER STATUS REPORT (PHASE 5)
# =====================================================

def supplier_order_status_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        s.supplier_id,

        s.supplier_name,

        SUM(CASE WHEN po.order_status='Delivered' THEN 1 ELSE 0 END) AS delivered_orders,

        SUM(CASE WHEN po.order_status='Pending' THEN 1 ELSE 0 END) AS pending_orders,

        SUM(CASE WHEN po.order_status='Cancelled' THEN 1 ELSE 0 END) AS cancelled_orders

    FROM Supplier s

    LEFT JOIN Purchase_Order po

    ON s.supplier_id = po.supplier_id

    GROUP BY s.supplier_id, s.supplier_name

    ORDER BY s.supplier_name

    """)

    rows = cursor.fetchall()

    print("\n========== SUPPLIER ORDER STATUS REPORT ==========")

    if len(rows) == 0:

        print("No Supplier Records Found")

    else:

        for row in rows:

            print("------------------------------------------")
            print("Supplier ID        :", row["supplier_id"])
            print("Supplier Name      :", row["supplier_name"])
            print("Delivered Orders   :", row["delivered_orders"])
            print("Pending Orders     :", row["pending_orders"])
            print("Cancelled Orders   :", row["cancelled_orders"])

    conn.close()

# =====================================================
# SUPPLIER PERFORMANCE SUMMARY (PHASE 5)
# =====================================================

def supplier_performance_summary():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        s.supplier_id,
        s.supplier_name,

        COUNT(po.purchase_order_id) AS total_orders,

        SUM(CASE
                WHEN po.order_status='Delivered'
                THEN 1
                ELSE 0
            END) AS delivered_orders,

        SUM(CASE
                WHEN po.order_status='Pending'
                THEN 1
                ELSE 0
            END) AS pending_orders,

        SUM(CASE
                WHEN po.order_status='Cancelled'
                THEN 1
                ELSE 0
            END) AS cancelled_orders,

        ROUND(
            (
                SUM(CASE
                        WHEN po.order_status='Delivered'
                        THEN 1
                        ELSE 0
                    END) * 100.0
            ) / NULLIF(COUNT(po.purchase_order_id),0),2
        ) AS delivery_percentage

    FROM Supplier s

    LEFT JOIN Purchase_Order po

    ON s.supplier_id = po.supplier_id

    GROUP BY s.supplier_id, s.supplier_name

    ORDER BY delivery_percentage DESC

    """)

    rows = cursor.fetchall()

    print("\n========== SUPPLIER PERFORMANCE SUMMARY ==========")

    if len(rows) == 0:

        print("No Supplier Data Available")

    else:

        for row in rows:

            print("-------------------------------------------")
            print("Supplier ID          :", row["supplier_id"])
            print("Supplier Name        :", row["supplier_name"])
            print("Total Orders         :", row["total_orders"])
            print("Delivered Orders     :", row["delivered_orders"])
            print("Pending Orders       :", row["pending_orders"])
            print("Cancelled Orders     :", row["cancelled_orders"])
            print("Delivery Percentage  :", row["delivery_percentage"] or 0, "%")

    conn.close()

# =====================================================
# PRODUCT MOVEMENT REPORT (PHASE 5)
# =====================================================

from database import get_connection

def product_movement_report():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT

        pm.movement_id,

        p.product_name,

        pm.movement_type,

        pm.quantity,

        pm.movement_date,

        pm.remarks

    FROM Product_Movement pm

    INNER JOIN Product p

    ON pm.product_id = p.product_id

    ORDER BY pm.movement_date DESC

    """)

    rows = cursor.fetchall()

    print("\n========== PRODUCT MOVEMENT REPORT ==========")

    if len(rows) == 0:

        print("No Product Movement Records Found")

    else:

        for row in rows:

            print("-------------------------------------------")
            print("Movement ID   :", row["movement_id"])
            print("Product       :", row["product_name"])
            print("Type          :", row["movement_type"])
            print("Quantity      :", row["quantity"])
            print("Date          :", row["movement_date"])
            print("Remarks       :", row["remarks"])

    conn.close()

# =====================================================
# PRODUCT WISE MOVEMENT REPORT (PHASE 5)
# =====================================================

def product_wise_movement_report():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))

        cursor.execute("""

        SELECT

            p.product_name,

            pm.movement_type,

            pm.quantity,

            pm.movement_date,

            pm.remarks

        FROM Product_Movement pm

        INNER JOIN Product p

        ON pm.product_id = p.product_id

        WHERE pm.product_id=?

        ORDER BY pm.movement_date DESC

        """, (product_id,))

        rows = cursor.fetchall()

        print("\n========== PRODUCT MOVEMENT HISTORY ==========")

        if len(rows) == 0:

            print("No Movement History Found")

        else:

            print("Product :", rows[0]["product_name"])

            for row in rows:

                print("--------------------------------------")
                print("Movement Type :", row["movement_type"])
                print("Quantity      :", row["quantity"])
                print("Date          :", row["movement_date"])
                print("Remarks       :", row["remarks"])

    except Exception as e:

        print("Error :", e)

    finally:

        conn.close()

# =====================================================
# MOVEMENT TYPE REPORT (PHASE 5)
# =====================================================

def movement_type_report():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        print("\n========== MOVEMENT REPORT ==========")
        print("1. Purchase")
        print("2. Sale")
        print("3. Return")
        print("4. Transfer")

        choice = input("Select Movement Type : ")

        movement_map = {
            "1": "Purchase",
            "2": "Sale",
            "3": "Return",
            "4": "Transfer"
        }

        if choice not in movement_map:
            print("Invalid Choice")
            return

        movement_type = movement_map[choice]

        cursor.execute("""

        SELECT

            pm.movement_id,
            p.product_name,
            pm.quantity,
            pm.movement_date,
            pm.remarks

        FROM Product_Movement pm

        INNER JOIN Product p

        ON pm.product_id = p.product_id

        WHERE pm.movement_type=?

        ORDER BY pm.movement_date DESC

        """, (movement_type,))

        rows = cursor.fetchall()

        print(f"\n========== {movement_type.upper()} MOVEMENT REPORT ==========")

        if len(rows) == 0:

            print("No Records Found")

        else:

            for row in rows:

                print("--------------------------------------")
                print("Movement ID :", row["movement_id"])
                print("Product     :", row["product_name"])
                print("Quantity    :", row["quantity"])
                print("Date        :", row["movement_date"])
                print("Remarks     :", row["remarks"])

    except Exception as e:

        print("Error :", e)

    finally:

        conn.close()

from database import get_connection

def batch_product_report():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                p.product_name,
                b.batch_number,
                b.manufacturing_date,
                b.expiry_date,
                b.quantity
            FROM batches b
            JOIN Product p
            ON b.product_id = p.product_id
            ORDER BY p.product_name
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Batch Records Found.")
            return

        print("\n========== Batch Wise Product Report ==========\n")

        for row in records:

            print(f"Product Name       : {row['product_name']}")
            print(f"Batch Number       : {row['batch_number']}")
            print(f"Manufacturing Date : {row['manufacturing_date']}")
            print(f"Expiry Date        : {row['expiry_date']}")
            print(f"Available Quantity : {row['quantity']}")
            print("-"*50)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

def supplier_invoice_report():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                i.invoice_id,
                s.supplier_name,
                i.invoice_amount,
                i.payment_status,
                i.invoice_date
            FROM invoices i
            JOIN Supplier s
            ON i.supplier_id=s.supplier_id
            ORDER BY i.invoice_date DESC
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Invoice Records Found.")
            return

        print("\n========== Supplier Invoice Summary ==========\n")

        for row in records:

            print(f"Invoice ID     : {row['invoice_id']}")
            print(f"Supplier Name  : {row['supplier_name']}")
            print(f"Invoice Amount : {row['invoice_amount']}")
            print(f"Status         : {row['payment_status']}")
            print(f"Invoice Date   : {row['invoice_date']}")
            print("-"*50)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

def product_return_report():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                p.product_name,
                s.supplier_name,
                sr.return_quantity,
                sr.return_reason,
                sr.return_date
            FROM supplier_returns sr
            JOIN Product p
            ON sr.product_id=p.product_id
            JOIN Supplier s
            ON sr.supplier_id=s.supplier_id
            ORDER BY sr.return_date DESC
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Return Records Found.")
            return

        print("\n========== Product Return Report ==========\n")

        for row in records:

            print(f"Product Name    : {row['product_name']}")
            print(f"Supplier Name   : {row['supplier_name']}")
            print(f"Returned Qty    : {row['return_quantity']}")
            print(f"Reason          : {row['return_reason']}")
            print(f"Return Date     : {row['return_date']}")
            print("-"*50)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()
def inventory_reconciliation_report():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                p.product_name,
                ir.system_stock,
                ir.physical_stock,
                ir.difference,
                ir.verification_date
            FROM inventory_reconciliation ir
            JOIN Product p
            ON ir.product_id = p.product_id
            ORDER BY ir.verification_date DESC
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Reconciliation Records Found.")
            return

        print("\n========== Inventory Reconciliation Report ==========\n")

        for row in records:

            print(f"Product Name      : {row['product_name']}")
            print(f"System Stock      : {row['system_stock']}")
            print(f"Physical Stock    : {row['physical_stock']}")
            print(f"Difference        : {row['difference']}")
            print(f"Verification Date : {row['verification_date']}")
            print("-" * 50)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()
from datetime import datetime, timedelta

def expiring_products_report():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        today = datetime.today().date()
        next30 = today + timedelta(days=30)

        cursor.execute("""
            SELECT
                p.product_name,
                b.batch_number,
                b.expiry_date,
                b.quantity
            FROM batches b
            JOIN Product p
            ON b.product_id = p.product_id
        """)

        records = cursor.fetchall()

        print("\n========== Expiring Products Report ==========\n")

        found = False

        for row in records:

            expiry = datetime.strptime(
                row["expiry_date"],
                "%Y-%m-%d"
            ).date()

            if today <= expiry <= next30:

                found = True

                print(f"Product Name : {row['product_name']}")
                print(f"Batch Number : {row['batch_number']}")
                print(f"Expiry Date  : {row['expiry_date']}")
                print(f"Quantity     : {row['quantity']}")
                print("-" * 50)

        if not found:
            print("No Products Expiring Within 30 Days.")

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

def pending_supplier_payment_report():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                i.invoice_id,
                s.supplier_name,
                i.invoice_amount,
                i.invoice_date,
                i.payment_status
            FROM invoices i
            JOIN Supplier s
            ON i.supplier_id = s.supplier_id
            WHERE LOWER(i.payment_status)='pending'
            ORDER BY i.invoice_date
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Pending Supplier Payments.")
            return

        print("\n========== Pending Supplier Payment Report ==========\n")

        for row in records:

            print(f"Invoice ID     : {row['invoice_id']}")
            print(f"Supplier Name  : {row['supplier_name']}")
            print(f"Invoice Amount : {row['invoice_amount']}")
            print(f"Invoice Date   : {row['invoice_date']}")
            print(f"Status         : {row['payment_status']}")
            print("-" * 50)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

if __name__ == "__main__":

    batch_product_report()

    supplier_invoice_report()

    product_return_report()

    inventory_reconciliation_report()

    expiring_products_report()

    pending_supplier_payment_report()