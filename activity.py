from database import get_connection
from datetime import datetime


# ==========================================================
# ADD ACTIVITY LOG
# ==========================================================

def log_activity(cursor, module_name, action_performed, user_name="Admin"):

    action_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    activity = f"{module_name}: {action_performed}"

    cursor.execute("""

        INSERT INTO Activity_Log
        (
            activity,
            activity_time,
            module_name,
            action_performed,
            user_name,
            action_datetime
        )

        VALUES (?, ?, ?, ?, ?, ?)

    """, (

        activity,
        action_datetime,
        module_name,
        action_performed,
        user_name,
        action_datetime

    ))


def add_activity(module_name, action_performed, user_name="Admin"):

    conn = get_connection()
    cursor = conn.cursor()
    log_activity(cursor, module_name, action_performed, user_name)

    conn.commit()
    conn.close()


# ==========================================================
# VIEW ACTIVITY LOG
# ==========================================================

def view_activity_log():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT *
        FROM Activity_Log
        ORDER BY log_id DESC

    """)

    rows = cursor.fetchall()

    if not rows:
        print("No Activity Found.")
        conn.close()
        return

    print("\n========== ACTIVITY LOG ==========")

    for row in rows:

        print("--------------------------------------")
        print("Log ID      :", row["log_id"])
        print("Module      :", row["module_name"] or "-")
        print("Action      :", row["action_performed"] or row["activity"])
        print("User        :", row["user_name"] or "-")
        print("Date & Time :", row["action_datetime"] or row["activity_time"])

    conn.close()
