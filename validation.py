from database import get_connection
from datetime import datetime

def validate_product(product_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM Product WHERE product_id=?",
        (product_id,)
    )

    product = cursor.fetchone()

    conn.close()

    return product is not None

def validate_supplier(supplier_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM Supplier WHERE supplier_id=?",
        (supplier_id,)
    )

    supplier = cursor.fetchone()

    conn.close()

    return supplier is not None

def validate_batch_number(batch_number):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM batches WHERE batch_number=?",
        (batch_number,)
    )

    batch = cursor.fetchone()

    conn.close()

    return batch is None

def validate_invoice(purchase_order_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM invoices WHERE purchase_order_id=?",
        (purchase_order_id,)
    )

    invoice = cursor.fetchone()

    conn.close()

    return invoice is None

def validate_invoice_amount(amount):

    return amount > 0

def validate_dates(mfg_date, exp_date):

    mfg = datetime.strptime(mfg_date, "%Y-%m-%d")
    exp = datetime.strptime(exp_date, "%Y-%m-%d")

    return exp > mfg

def validate_return_quantity(batch_id, return_qty):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT quantity FROM batches WHERE batch_id=?",
        (batch_id,)
    )

    batch = cursor.fetchone()

    conn.close()

    if batch is None:
        return False

    return return_qty <= batch["quantity"]

if __name__ == "__main__":

    print(validate_product(1))

    print(validate_supplier(1))

    print(validate_batch_number("B001"))

    print(validate_invoice(1))

    print(validate_invoice_amount(500))

    print(validate_dates("2026-01-01","2027-01-01"))

    print(validate_return_quantity(1,5))