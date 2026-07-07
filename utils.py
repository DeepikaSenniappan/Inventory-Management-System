from datetime import datetime


# =====================================================
# UPDATE PRODUCT STATUS
# =====================================================

def update_product_status(cursor, product_id):

    cursor.execute("""

    SELECT
        quantity,
        minimum_stock,
        expiry_date

    FROM Product

    WHERE product_id=?

    """,(product_id,))

    product = cursor.fetchone()

    if product is None:
        return

    today = datetime.now().strftime("%Y-%m-%d")

    if product["expiry_date"] and product["expiry_date"] < today:

        status = "Expired"

    elif product["quantity"] == 0:

        status = "Out of Stock"

    elif product["quantity"] <= product["minimum_stock"]:

        status = "Low Stock"

    else:

        status = "Available"

    cursor.execute("""

    UPDATE Product

    SET status=?

    WHERE product_id=?

    """,(status,product_id))


# =====================================================
# INVENTORY AUDIT
# =====================================================

def inventory_audit(cursor,
                    product_id,
                    previous_quantity,
                    updated_quantity,
                    action):

    cursor.execute("""

    INSERT INTO Inventory_Audit(

        product_id,
        previous_quantity,
        updated_quantity,
        action_performed,
        action_datetime

    )

    VALUES(?,?,?,?,?)

    """,(product_id,
         previous_quantity,
         updated_quantity,
         action,
         datetime.now().strftime("%Y-%m-%d %H:%M:%S")))