from database import get_connection
from datetime import datetime


# =====================================================
# ADD CATEGORY
# =====================================================

def add_category():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        category_name = input("Enter Category Name : ")

        cursor.execute("""

        SELECT *

        FROM Category

        WHERE category_name=?

        """,(category_name,))

        if cursor.fetchone():

            print("Category Already Exists")

            conn.close()

            return

        cursor.execute("""

        INSERT INTO Category(category_name)

        VALUES(?)

        """,(category_name,))

        cursor.execute("""

        INSERT INTO Activity_Log(activity,activity_time)

        VALUES(?,?)

        """,(
            "Category Added",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()

        print("Category Added Successfully")

    except Exception as e:

        print("Error :",e)

    finally:

        conn.close()


# =====================================================
# VIEW CATEGORIES
# =====================================================

def view_categories():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT *

    FROM Category

    ORDER BY category_name

    """)

    rows = cursor.fetchall()

    print("\n========== CATEGORY LIST ==========")

    if len(rows)==0:

        print("No Categories Found")

    else:

        for row in rows:

            print("--------------------------------")
            print("Category ID :",row["category_id"])
            print("Category Name :",row["category_name"])

    conn.close()


# =====================================================
# UPDATE CATEGORY
# =====================================================

def update_category():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        category_id = int(input("Enter Category ID : "))

        new_name = input("Enter New Category Name : ")

        cursor.execute("""

        UPDATE Category

        SET category_name=?

        WHERE category_id=?

        """,(new_name,category_id))

        cursor.execute("""

        INSERT INTO Activity_Log(activity,activity_time)

        VALUES(?,?)

        """,(
            "Category Updated",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()

        print("Category Updated Successfully")

    except Exception as e:

        print("Error :",e)

    finally:

        conn.close()


# =====================================================
# DELETE CATEGORY
# =====================================================

def delete_category():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        category_id = int(input("Enter Category ID : "))

        cursor.execute("""

        DELETE FROM Category

        WHERE category_id=?

        """,(category_id,))

        cursor.execute("""

        INSERT INTO Activity_Log(activity,activity_time)

        VALUES(?,?)

        """,(
            "Category Deleted",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()

        print("Category Deleted Successfully")

    except Exception as e:

        print("Error :",e)

    finally:

        conn.close()


# =====================================================
# ASSIGN CATEGORY TO PRODUCT
# =====================================================

def assign_category():

    conn = get_connection()
    cursor = conn.cursor()

    try:

        product_id = int(input("Enter Product ID : "))

        category = input("Enter Category Name : ")

        cursor.execute("""

        UPDATE Product

        SET category=?

        WHERE product_id=?

        """,(category,product_id))

        cursor.execute("""

        INSERT INTO Activity_Log(activity,activity_time)

        VALUES(?,?)

        """,(
            "Category Assigned",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()

        print("Category Assigned Successfully")

    except Exception as e:

        print("Error :",e)

    finally:

        conn.close()