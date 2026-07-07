from database import get_connection

# =====================================================
# SEARCH PRODUCT BY NAME (PHASE 5)
# =====================================================

def search_product_by_name():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_name = input("Enter Product Name : ")

        cursor.execute("""

        SELECT *

        FROM Product

        WHERE product_name LIKE ?

        ORDER BY product_name

        """, ('%' + product_name + '%',))

        rows = cursor.fetchall()

        print("\n========== PRODUCT SEARCH ==========")

        if len(rows) == 0:

            print("No Products Found")

        else:

            for row in rows:

                print("--------------------------------------")
                print("Product ID   :", row["product_id"])
                print("Product Name :", row["product_name"])
                print("Category     :", row["category"])
                print("Price        :", row["price"])
                print("Quantity     :", row["quantity"])

    except Exception as e:

        print("Error :", e)

    finally:

        conn.close()

# =====================================================
# SEARCH PRODUCT BY CATEGORY (PHASE 5)
# =====================================================

def search_product_by_category():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        category = input("Enter Category : ")

        cursor.execute("""

        SELECT *

        FROM Product

        WHERE category LIKE ?

        ORDER BY product_name

        """, ('%' + category + '%',))

        rows = cursor.fetchall()

        print("\n========== CATEGORY SEARCH ==========")

        if len(rows) == 0:

            print("No Products Found")

        else:

            for row in rows:

                print("--------------------------------------")
                print("Product ID   :", row["product_id"])
                print("Product Name :", row["product_name"])
                print("Category     :", row["category"])
                print("Price        :", row["price"])
                print("Quantity     :", row["quantity"])

    except Exception as e:

        print("Error :", e)

    finally:

        conn.close()


# =====================================================
# SEARCH PRODUCTS BY SUPPLIER (PHASE 5)
# =====================================================

def search_product_by_supplier():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        supplier = input("Enter Supplier Name : ")

        cursor.execute("""

        SELECT

            p.product_id,
            p.product_name,
            p.category,
            p.price,
            p.quantity,
            s.supplier_name

        FROM Product p

        INNER JOIN Supplier s

        ON p.supplier_id = s.supplier_id

        WHERE s.supplier_name LIKE ?

        ORDER BY p.product_name

        """, ('%' + supplier + '%',))

        rows = cursor.fetchall()

        print("\n========== SUPPLIER SEARCH ==========")

        if len(rows) == 0:

            print("No Products Found")

        else:

            for row in rows:

                print("--------------------------------------")
                print("Product ID   :", row["product_id"])
                print("Product Name :", row["product_name"])
                print("Category     :", row["category"])
                print("Supplier     :", row["supplier_name"])
                print("Price        :", row["price"])
                print("Quantity     :", row["quantity"])

    except Exception as e:

        print("Error :", e)

    finally:

        conn.close()

# =====================================================
# SEARCH PURCHASE ORDER BY ID (PHASE 5)
# =====================================================

def search_purchase_order():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        purchase_order_id = int(input("Enter Purchase Order ID : "))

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

        WHERE po.purchase_order_id=?

        """, (purchase_order_id,))

        row = cursor.fetchone()

        print("\n========== PURCHASE ORDER ==========")

        if row is None:

            print("Purchase Order Not Found")

        else:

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
# SEARCH SALES ORDER BY ID (PHASE 5)
# =====================================================

def search_sales_order():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        sales_order_id = int(input("Enter Sales Order ID : "))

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

        WHERE so.sales_order_id=?

        """, (sales_order_id,))

        row = cursor.fetchone()

        print("\n========== SALES ORDER ==========")

        if row is None:

            print("Sales Order Not Found")

        else:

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