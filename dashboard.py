from database import get_connection
import sqlite3
from datetime import datetime, timedelta

def batch_stock_summary():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                p.product_name,
                b.batch_number,
                b.quantity,
                b.expiry_date
            FROM batches b
            JOIN Product p
            ON b.product_id = p.product_id
            ORDER BY p.product_name
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Batch Records Found.")
            return

        print("\n========== Batch Wise Stock Summary ==========\n")

        for row in records:

            print(f"Product Name : {row['product_name']}")
            print(f"Batch Number : {row['batch_number']}")
            print(f"Quantity     : {row['quantity']}")
            print(f"Expiry Date  : {row['expiry_date']}")
            print("-" * 40)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

def expiring_products():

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

        found = False

        print("\n========== Expiring Products ==========\n")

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
                print("-" * 40)

        if not found:
            print("No Products Expiring Within 30 Days.")

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

def returned_products():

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
            ON sr.product_id = p.product_id
            JOIN Supplier s
            ON sr.supplier_id = s.supplier_id
            ORDER BY sr.return_date DESC
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Returned Products Found.")
            return

        print("\n========== Returned Products ==========\n")

        for row in records:

            print(f"Product Name    : {row['product_name']}")
            print(f"Supplier Name   : {row['supplier_name']}")
            print(f"Return Quantity : {row['return_quantity']}")
            print(f"Return Reason   : {row['return_reason']}")
            print(f"Return Date     : {row['return_date']}")
            print("-" * 45)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

def pending_supplier_payments():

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
            print("\nNo Pending Payments.")
            return

        print("\n========== Pending Supplier Payments ==========\n")

        for row in records:

            print(f"Invoice ID     : {row['invoice_id']}")
            print(f"Supplier Name  : {row['supplier_name']}")
            print(f"Invoice Amount : {row['invoice_amount']}")
            print(f"Invoice Date   : {row['invoice_date']}")
            print(f"Status         : {row['payment_status']}")
            print("-" * 45)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

def stock_verification():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                product_name,
                quantity,
                minimum_stock
            FROM Product
            WHERE quantity <= minimum_stock
            ORDER BY product_name
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Products Require Stock Verification.")
            return

        print("\n========== Products Requiring Stock Verification ==========\n")

        for row in records:

            print(f"Product Name  : {row['product_name']}")
            print(f"Current Stock : {row['quantity']}")
            print(f"Minimum Stock : {row['minimum_stock']}")
            print("-" * 45)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

if __name__ == "__main__":
    batch_stock_summary()

    expiring_products()

    returned_products()

    pending_supplier_payments()

    stock_verification()