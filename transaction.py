from database import get_connection


# =====================================================
# VIEW ALL TRANSACTIONS
# =====================================================

def transaction_history():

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

    ORDER BY Inventory_Transaction.transaction_id DESC

    """)

    rows = cursor.fetchall()

    print("\n==========================================")
    print("       INVENTORY TRANSACTION HISTORY")
    print("==========================================")

    if len(rows) == 0:

        print("No Transactions Found")

    else:

        for row in rows:

            print("--------------------------------------")
            print("Transaction ID :", row["transaction_id"])
            print("Product        :", row["product_name"])
            print("Type           :", row["transaction_type"])
            print("Quantity       :", row["quantity"])
            print("Date           :", row["transaction_date"])

    conn.close()


# =====================================================
# PURCHASE TRANSACTIONS
# =====================================================

def purchase_transactions():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT
        Inventory_Transaction.transaction_id,
        Product.product_name,
        Inventory_Transaction.quantity,
        Inventory_Transaction.transaction_date

    FROM Inventory_Transaction

    INNER JOIN Product

    ON Product.product_id = Inventory_Transaction.product_id

    WHERE transaction_type='Purchase'

    ORDER BY transaction_id DESC

    """)

    rows = cursor.fetchall()

    print("\n========== PURCHASE TRANSACTIONS ==========")

    if len(rows)==0:

        print("No Purchase Transactions")

    else:

        for row in rows:

            print("--------------------------------")
            print("Transaction :",row["transaction_id"])
            print("Product     :",row["product_name"])
            print("Quantity    :",row["quantity"])
            print("Date        :",row["transaction_date"])

    conn.close()


# =====================================================
# SALES TRANSACTIONS
# =====================================================

def sales_transactions():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT
        Inventory_Transaction.transaction_id,
        Product.product_name,
        Inventory_Transaction.quantity,
        Inventory_Transaction.transaction_date

    FROM Inventory_Transaction

    INNER JOIN Product

    ON Product.product_id = Inventory_Transaction.product_id

    WHERE transaction_type='Sale'

    ORDER BY transaction_id DESC

    """)

    rows = cursor.fetchall()

    print("\n========== SALES TRANSACTIONS ==========")

    if len(rows)==0:

        print("No Sales Transactions")

    else:

        for row in rows:

            print("--------------------------------")
            print("Transaction :",row["transaction_id"])
            print("Product     :",row["product_name"])
            print("Quantity    :",row["quantity"])
            print("Date        :",row["transaction_date"])

    conn.close()


# =====================================================
# TODAY TRANSACTIONS
# =====================================================

def today_transactions():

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

    print("\n========== TODAY TRANSACTIONS ==========")

    if len(rows)==0:

        print("No Transactions Today")

    else:

        for row in rows:

            print("--------------------------------")
            print("Transaction :",row["transaction_id"])
            print("Product     :",row["product_name"])
            print("Type        :",row["transaction_type"])
            print("Quantity    :",row["quantity"])
            print("Date        :",row["transaction_date"])

    conn.close()