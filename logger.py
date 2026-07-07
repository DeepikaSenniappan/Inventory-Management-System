from database import get_connection


# =====================================================
# VIEW ACTIVITY LOG
# =====================================================

def view_activity_log():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT
        log_id,
        COALESCE(activity, module_name || ': ' || action_performed) AS activity,
        COALESCE(activity_time, action_datetime) AS activity_time

    FROM Activity_Log

    ORDER BY log_id DESC

    """)

    rows = cursor.fetchall()

    print("\n========================================")
    print("            ACTIVITY LOG")
    print("========================================")

    if len(rows) == 0:

        print("No Activity Found")

    else:

        for row in rows:

            print("--------------------------------")
            print("Log ID   :", row["log_id"])
            print("Activity :", row["activity"])
            print("Time     :", row["activity_time"])

    conn.close()


# =====================================================
# TODAY ACTIVITY LOG
# =====================================================

def today_activity():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

    SELECT
        log_id,
        COALESCE(activity, module_name || ': ' || action_performed) AS activity,
        COALESCE(activity_time, action_datetime) AS activity_time

    FROM Activity_Log

    WHERE DATE(COALESCE(activity_time, action_datetime))=DATE('now')

    ORDER BY log_id DESC

    """)

    rows = cursor.fetchall()

    print("\n========== TODAY ACTIVITY ==========")

    if len(rows) == 0:

        print("No Activity Today")

    else:

        for row in rows:

            print("--------------------------------")
            print("Log ID   :", row["log_id"])
            print("Activity :", row["activity"])
            print("Time     :", row["activity_time"])

    conn.close()


# =====================================================
# SEARCH ACTIVITY
# =====================================================

def search_activity():

    conn = get_connection()
    cursor = conn.cursor()

    keyword = input("Enter Activity Keyword : ")

    cursor.execute("""

    SELECT
        log_id,
        COALESCE(activity, module_name || ': ' || action_performed) AS activity,
        COALESCE(activity_time, action_datetime) AS activity_time

    FROM Activity_Log

    WHERE COALESCE(activity, module_name || ': ' || action_performed) LIKE ?

    ORDER BY log_id DESC

    """, ('%' + keyword + '%',))

    rows = cursor.fetchall()

    print("\n========== SEARCH RESULT ==========")

    if len(rows) == 0:

        print("No Matching Activity Found")

    else:

        for row in rows:

            print("--------------------------------")
            print("Log ID   :", row["log_id"])
            print("Activity :", row["activity"])
            print("Time     :", row["activity_time"])

    conn.close()


# =====================================================
# CLEAR ACTIVITY LOG
# =====================================================

def clear_activity_log():

    conn = get_connection()
    cursor = conn.cursor()

    confirm = input("Delete All Activity Logs? (yes/no): ")

    if confirm.lower() == "yes":

        cursor.execute("""

        DELETE FROM Activity_Log

        """)

        conn.commit()

        print("Activity Log Cleared Successfully")

    else:

        print("Operation Cancelled")

    conn.close()
