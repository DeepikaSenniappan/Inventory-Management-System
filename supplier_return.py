from database import get_connection
import sqlite3
from datetime import datetime

def return_product():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))
        supplier_id = int(input("Enter Supplier ID : "))
        batch_id = int(input("Enter Batch ID : "))
        return_quantity = int(input("Enter Return Quantity : "))
        return_reason = input("Enter Return Reason : ")

        return_date = datetime.now().strftime("%Y-%m-%d")

        # Product Validation
        cursor.execute(
            "SELECT * FROM Product WHERE product_id=?",
            (product_id,)
        )

        product = cursor.fetchone()

        if not product:
            print("X Product Not Found.")
            return

        # Supplier Validation
        cursor.execute(
            "SELECT * FROM Supplier WHERE supplier_id=?",
            (supplier_id,)
        )

        supplier = cursor.fetchone()

        if not supplier:
            print("X Supplier Not Found.")
            return

        # Batch Validation
        cursor.execute(
            "SELECT * FROM batches WHERE batch_id=?",
            (batch_id,)
        )

        batch = cursor.fetchone()

        if not batch:
            print("X Batch Not Found.")
            return

        if return_quantity > batch["quantity"]:
            print("X Return Quantity Exceeds Available Batch Stock.")
            return

        # Update Batch Quantity
        new_batch_qty = batch["quantity"] - return_quantity

        cursor.execute("""
            UPDATE batches
            SET quantity = ?
            WHERE batch_id = ?
        """, (
            new_batch_qty,
            batch_id
        ))

        # Update Product Quantity
        cursor.execute("""
            UPDATE Product
            SET quantity = quantity - ?
            WHERE product_id = ?
        """, (
            return_quantity,
            product_id
        ))
        # Insert Return History
        cursor.execute("""
            INSERT INTO supplier_returns
            (
                product_id,
                supplier_id,
                batch_id,
                return_quantity,
                return_reason,
                return_date
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            product_id,
            supplier_id,
            batch_id,
            return_quantity,
            return_reason,
            return_date
        ))

        conn.commit()

        print("OK Product Returned Successfully.")

    except ValueError:
        print("X Invalid Input.")

    except sqlite3.Error as e:
        print("Database Error :", e)

    finally:
        conn.close()


def view_return_history():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                sr.return_id,
                p.product_name,
                s.supplier_name,
                b.batch_number,
                sr.return_quantity,
                sr.return_reason,
                sr.return_date
            FROM supplier_returns sr
            JOIN Product p
                ON sr.product_id = p.product_id
            JOIN Supplier s
                ON sr.supplier_id = s.supplier_id
            JOIN batches b
                ON sr.batch_id = b.batch_id
            ORDER BY sr.return_id DESC
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Return History Found.")
            return

        print("\n========== Supplier Return History ==========\n")

        for row in records:

            print(f"Return ID       : {row['return_id']}")
            print(f"Product Name    : {row['product_name']}")
            print(f"Supplier Name   : {row['supplier_name']}")
            print(f"Batch Number    : {row['batch_number']}")
            print(f"Return Quantity : {row['return_quantity']}")
            print(f"Return Reason   : {row['return_reason']}")
            print(f"Return Date     : {row['return_date']}")
            print("-" * 45)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()

if __name__ == "__main__":
    return_product()

    view_return_history()