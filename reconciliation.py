from database import get_connection
import sqlite3
from datetime import datetime

def compare_stock():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))
        physical_stock = int(input("Enter Physical Stock : "))

        # Check Product
        cursor.execute("""
            SELECT *
            FROM Product
            WHERE product_id = ?
        """, (product_id,))

        product = cursor.fetchone()

        if not product:
            print("X Product Not Found.")
            return

        system_stock = product["quantity"]

        difference = physical_stock - system_stock

        verification_date = datetime.now().strftime("%Y-%m-%d")

        cursor.execute("""
            INSERT INTO inventory_reconciliation
            (
                product_id,
                physical_stock,
                system_stock,
                difference,
                verification_date
            )
            VALUES
            (?, ?, ?, ?, ?)
        """,
        (
            product_id,
            physical_stock,
            system_stock,
            difference,
            verification_date
        ))

        conn.commit()

        print("\n========== Reconciliation Result ==========")
        print("System Stock   :", system_stock)
        print("Physical Stock :", physical_stock)
        print("Difference     :", difference)

    except ValueError:
        print("X Invalid Input.")

    except sqlite3.Error as e:
        print("Database Error :", e)

    finally:
        conn.close()

def update_inventory():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))

        # Check Product
        cursor.execute("""
            SELECT *
            FROM Product
            WHERE product_id = ?
        """, (product_id,))

        product = cursor.fetchone()

        if not product:
            print("X Product Not Found.")
            return

        physical_stock = int(input("Enter Verified Physical Stock : "))

        cursor.execute("""
            UPDATE Product
            SET quantity = ?
            WHERE product_id = ?
        """, (
            physical_stock,
            product_id
        ))

        conn.commit()

        print("OK Inventory Updated Successfully.")

    except ValueError:
        print("X Invalid Input.")

    except sqlite3.Error as e:
        print("Database Error :", e)

    finally:
        conn.close()

def reconciliation_history():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                ir.reconciliation_id,
                p.product_name,
                ir.system_stock,
                ir.physical_stock,
                ir.difference,
                ir.verification_date
            FROM inventory_reconciliation ir
            JOIN Product p
            ON ir.product_id = p.product_id
            ORDER BY ir.reconciliation_id DESC
        """)

        records = cursor.fetchall()

        if not records:
            print("\nNo Reconciliation Records Found.")
            return

        print("\n========== Inventory Reconciliation History ==========\n")

        for row in records:

            print(f"Reconciliation ID : {row['reconciliation_id']}")
            print(f"Product Name      : {row['product_name']}")
            print(f"System Stock      : {row['system_stock']}")
            print(f"Physical Stock    : {row['physical_stock']}")
            print(f"Difference        : {row['difference']}")
            print(f"Verification Date : {row['verification_date']}")
            print("-" * 45)

    except Exception as e:
        print("Error :", e)

    finally:
        conn.close()


if __name__ == "__main__":
    compare_stock()
    update_inventory()
    reconciliation_history()