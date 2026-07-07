from database import get_connection
import sqlite3
from datetime import datetime

def add_invoice():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        supplier_id = int(input("Enter Supplier ID : "))
        purchase_order_id = int(input("Enter Purchase Order ID : "))
        invoice_date = input("Enter Invoice Date (YYYY-MM-DD) : ")
        invoice_amount = float(input("Enter Invoice Amount : "))
        payment_status = input("Enter Payment Status (Pending/Paid) : ")

        # Supplier Validation
        cursor.execute(
            "SELECT * FROM Supplier WHERE Supplier_ID=?",
            (supplier_id,)
        )

        if not cursor.fetchone():
            print("X Supplier ID Not Found.")
            return

        # Purchase Order Validation
        cursor.execute(
            "SELECT * FROM Purchase WHERE Purchase_ID=?",
            (purchase_order_id,)
        )

        if not cursor.fetchone():
            print("X Purchase Order Not Found.")
            return

        # Duplicate Invoice Check
        cursor.execute(
            "SELECT * FROM invoices WHERE purchase_order_id=?",
            (purchase_order_id,)
        )

        if cursor.fetchone():
            print("X Invoice Already Exists For This Purchase Order.")
            return

        if invoice_amount <= 0:
            print("X Invoice Amount Must Be Greater Than Zero.")
            return

        cursor.execute("""
            INSERT INTO invoices
            (
                supplier_id,
                purchase_order_id,
                invoice_date,
                invoice_amount,
                payment_status
            )
            VALUES
            (?, ?, ?, ?, ?)
        """,
        (
            supplier_id,
            purchase_order_id,
            invoice_date,
            invoice_amount,
            payment_status
        ))

        conn.commit()

        print("OK Invoice Added Successfully.")

    except ValueError:
        print("X Invalid Input.")

    except sqlite3.Error as e:
        print("Database Error :", e)

    finally:
        conn.close()

def view_invoice():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                i.invoice_id,
                s.Supplier_Name,
                i.purchase_order_id,
                i.invoice_date,
                i.invoice_amount,
                i.payment_status
            FROM invoices i
            JOIN Supplier s
            ON i.supplier_id = s.Supplier_ID
            ORDER BY i.invoice_id
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Invoice Records Found.")
            return

        print("\n========== Invoice Details ==========\n")

        for row in records:

            print(f"Invoice ID        : {row['invoice_id']}")
            print(f"Supplier Name     : {row['Supplier_Name']}")
            print(f"Purchase Order ID : {row['purchase_order_id']}")
            print(f"Invoice Date      : {row['invoice_date']}")
            print(f"Invoice Amount    : {row['invoice_amount']}")
            print(f"Payment Status    : {row['payment_status']}")
            print("-" * 45)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

def search_invoice():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        invoice_id = int(input("Enter Invoice ID : "))

        cursor.execute("""
            SELECT
                i.invoice_id,
                s.Supplier_Name,
                i.purchase_order_id,
                i.invoice_date,
                i.invoice_amount,
                i.payment_status
            FROM invoices i
            JOIN Supplier s
            ON i.supplier_id = s.Supplier_ID
            WHERE i.invoice_id = ?
        """, (invoice_id,))

        row = cursor.fetchone()

        if not row:
            print("X Invoice Not Found.")
            return

        print("\n========== Invoice Details ==========\n")
        print(f"Invoice ID        : {row['invoice_id']}")
        print(f"Supplier Name     : {row['Supplier_Name']}")
        print(f"Purchase Order ID : {row['purchase_order_id']}")
        print(f"Invoice Date      : {row['invoice_date']}")
        print(f"Invoice Amount    : {row['invoice_amount']}")
        print(f"Payment Status    : {row['payment_status']}")

    except ValueError:
        print("X Invalid Invoice ID.")

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

def update_payment_status():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        invoice_id = int(input("Enter Invoice ID : "))

        # Check Invoice Exists
        cursor.execute(
            "SELECT * FROM invoices WHERE invoice_id = ?",
            (invoice_id,)
        )

        invoice = cursor.fetchone()

        if not invoice:
            print("X Invoice Not Found.")
            return

        print("\nCurrent Payment Status :", invoice["payment_status"])

        payment_status = input("Enter New Payment Status (Pending/Paid): ")

        if payment_status.lower() not in ["pending", "paid"]:
            print("X Invalid Payment Status.")
            return

        cursor.execute("""
            UPDATE invoices
            SET payment_status = ?
            WHERE invoice_id = ?
        """, (
            payment_status.capitalize(),
            invoice_id
        ))

        conn.commit()

        print("OK Payment Status Updated Successfully.")

    except ValueError:
        print("X Invalid Invoice ID.")

    except sqlite3.Error as e:
        print("Database Error :", e)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

if __name__ == "__main__":
    add_invoice()

    view_invoice()

    search_invoice()

    update_payment_status()