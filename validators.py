from database import get_connection
from datetime import datetime

# =====================================================
# VALIDATE PURCHASE ORDER
# =====================================================

def validate_purchase_order(supplier_id,
                            order_date,
                            expected_delivery_date):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""

        SELECT *

        FROM Purchase_Order

        WHERE supplier_id=?
        AND order_date=?
        AND expected_delivery_date=?

        """, (

            supplier_id,
            order_date,
            expected_delivery_date

        ))

        if cursor.fetchone():

            return False, "Duplicate Purchase Order"

        if expected_delivery_date < order_date:

            return False, "Expected Delivery Date is Invalid"

        return True, "Valid Purchase Order"

    finally:

        conn.close()


# =====================================================
# VALIDATE SALES ORDER
# =====================================================

def validate_sales_order(product_id,
                         customer_name,
                         quantity):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""

        SELECT *

        FROM Product

        WHERE product_id=?

        """, (product_id,))

        product = cursor.fetchone()

        if product is None:

            return False, "Product Not Found"

        if quantity <= 0:

            return False, "Invalid Quantity"

        if quantity > product["quantity"]:

            return False, "Insufficient Stock"

        cursor.execute("""

        SELECT *

        FROM Sales_Order

        WHERE customer_name=?
        AND product_id=?
        AND quantity=?
        AND order_status='Pending'

        """, (

            customer_name,
            product_id,
            quantity

        ))

        if cursor.fetchone():

            return False, "Duplicate Sales Order"

        return True, "Valid Sales Order"

    finally:

        conn.close()