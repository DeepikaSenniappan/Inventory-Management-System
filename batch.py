from database import get_connection
import sqlite3
from datetime import datetime

def add_batch():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))
        batch_number = input("Enter Batch Number : ")
        manufacturing_date = input("Enter Manufacturing Date (YYYY-MM-DD) : ")
        expiry_date = input("Enter Expiry Date (YYYY-MM-DD) : ")
        quantity = int(input("Enter Quantity : "))

        # Check Product Exists
        cursor.execute(
            "SELECT * FROM Product WHERE Product_ID=?",
            (product_id,)
        )

        product = cursor.fetchone()

        if not product:
            print("X Product ID not found.")
            return

        # Duplicate Batch Number Check
        cursor.execute(
            "SELECT * FROM batches WHERE batch_number=?",
            (batch_number,)
        )

        if cursor.fetchone():
            print("X Batch Number already exists.")
            return

        # Date Validation
        mfg = datetime.strptime(manufacturing_date, "%Y-%m-%d")
        exp = datetime.strptime(expiry_date, "%Y-%m-%d")

        if exp <= mfg:
            print("X Expiry Date must be after Manufacturing Date.")
            return

        # Insert Batch
        cursor.execute("""
            INSERT INTO batches
            (product_id, batch_number, manufacturing_date, expiry_date, quantity)
            VALUES (?, ?, ?, ?, ?)
        """, (
            product_id,
            batch_number,
            manufacturing_date,
            expiry_date,
            quantity
        ))

        conn.commit()

        print("OK Batch Added Successfully.")

    except ValueError:
        print("X Invalid Input.")

    except sqlite3.IntegrityError:
        print("X Duplicate Batch Number.")

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

def view_batches():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                b.batch_id,
                p.Product_Name,
                b.batch_number,
                b.manufacturing_date,
                b.expiry_date,
                b.quantity
            FROM batches b
            JOIN Product p
            ON b.product_id = p.Product_ID
            ORDER BY b.batch_id
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Batch Records Found.")
            return

        print("\n========== Batch Details ==========\n")

        for row in records:
            print(f"Batch ID           : {row['batch_id']}")
            print(f"Product Name       : {row['Product_Name']}")
            print(f"Batch Number       : {row['batch_number']}")
            print(f"Manufacturing Date : {row['manufacturing_date']}")
            print(f"Expiry Date        : {row['expiry_date']}")
            print(f"Quantity           : {row['quantity']}")
            print("-" * 40)

    except Exception as e:
        print("Error:", e)

    finally:
        conn.close()

def update_batch():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        batch_id = int(input("Enter Batch ID to Update : "))

        # Check whether batch exists
        cursor.execute(
            "SELECT * FROM batches WHERE batch_id = ?",
            (batch_id,)
        )

        batch = cursor.fetchone()

        if not batch:
            print("X Batch ID not found.")
            return

        print("\nEnter New Batch Details")

        batch_number = input("Enter New Batch Number : ")
        manufacturing_date = input("Enter Manufacturing Date (YYYY-MM-DD) : ")
        expiry_date = input("Enter Expiry Date (YYYY-MM-DD) : ")
        quantity = int(input("Enter Quantity : "))

        # Check duplicate batch number
        cursor.execute("""
            SELECT * FROM batches
            WHERE batch_number = ? AND batch_id != ?
        """, (batch_number, batch_id))

        if cursor.fetchone():
            print("X Batch Number already exists.")
            return

        # Validate dates
        mfg = datetime.strptime(manufacturing_date, "%Y-%m-%d")
        exp = datetime.strptime(expiry_date, "%Y-%m-%d")

        if exp <= mfg:
            print("X Expiry Date must be after Manufacturing Date.")
            return

        cursor.execute("""
            UPDATE batches
            SET batch_number = ?,
                manufacturing_date = ?,
                expiry_date = ?,
                quantity = ?
            WHERE batch_id = ?
        """, (
            batch_number,
            manufacturing_date,
            expiry_date,
            quantity,
            batch_id
        ))

        conn.commit()

        print("OK Batch Updated Successfully.")

    except ValueError:
        print("X Invalid Input.")

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

def delete_batch():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        batch_id = int(input("Enter Batch ID to Delete : "))

        # Check whether batch exists
        cursor.execute(
            "SELECT * FROM batches WHERE batch_id = ?",
            (batch_id,)
        )

        batch = cursor.fetchone()

        if not batch:
            print("X Batch ID not found.")
            return

        confirm = input("Are you sure you want to delete this batch? (Y/N): ")

        if confirm.upper() != "Y":
            print("X Deletion Cancelled.")
            return

        cursor.execute(
            "DELETE FROM batches WHERE batch_id = ?",
            (batch_id,)
        )

        conn.commit()

        print("OK Batch Deleted Successfully.")

    except ValueError:
        print("X Invalid Input.")

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()
def batch_wise_stock():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                b.batch_id,
                p.Product_Name,
                b.batch_number,
                b.quantity,
                b.expiry_date
            FROM batches b
            JOIN Product p
            ON b.product_id = p.Product_ID
            ORDER BY p.Product_Name, b.expiry_date
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Batch Stock Available.")
            return

        print("\n========== Batch Wise Stock ==========\n")

        for row in records:

            print(f"Batch ID      : {row['batch_id']}")
            print(f"Product Name  : {row['Product_Name']}")
            print(f"Batch Number  : {row['batch_number']}")
            print(f"Available Qty : {row['quantity']}")
            print(f"Expiry Date   : {row['expiry_date']}")
            print("-" * 40)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()
