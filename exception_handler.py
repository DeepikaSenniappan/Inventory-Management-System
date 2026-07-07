# ==========================================================
# Exception Handler Module
# Handles all common exceptions used in the Inventory System
# ==========================================================

import sqlite3


def handle_exception(error):

    # SQLite Integrity Errors
    if isinstance(error, sqlite3.IntegrityError):
        print("\nX Integrity Error")
        print("Reason :", error)

    # SQLite Operational Errors
    elif isinstance(error, sqlite3.OperationalError):
        print("\nX Operational Error")
        print("Reason :", error)

    # SQLite Database Errors
    elif isinstance(error, sqlite3.DatabaseError):
        print("\nX Database Error")
        print("Reason :", error)

    # Value Errors
    elif isinstance(error, ValueError):
        print("\nX Invalid Input")
        print("Please enter the correct value.")

    # Any Other Error
    else:
        print("\nX Unexpected Error")
        print("Reason :", error)


# ==========================================================
# Validation Messages
# ==========================================================

def invalid_product():
    print("X Invalid Product ID.")


def invalid_supplier():
    print("X Invalid Supplier ID.")


def invalid_customer():
    print("X Invalid Customer ID.")


def invalid_batch():
    print("X Invalid Batch ID.")


def invalid_invoice():
    print("X Invalid Invoice ID.")


def duplicate_batch():
    print("X Batch Number Already Exists.")


def duplicate_invoice():
    print("X Invoice Already Exists For This Purchase Order.")


def invalid_invoice_amount():
    print("X Invoice Amount Must Be Greater Than Zero.")


def invalid_dates():
    print("X Expiry Date Must Be Greater Than Manufacturing Date.")


def insufficient_stock():
    print("X Return Quantity Exceeds Available Stock.")


def invalid_payment_status():
    print("X Invalid Payment Status. Enter Pending or Paid.")


def record_not_found():
    print("X Record Not Found.")


# ==========================================================
# Success Messages
# ==========================================================

def success(message):
    print(f"\nOK {message}")


# ==========================================================
# Transaction Messages
# ==========================================================

def transaction_failed():
    print("\nX Database Transaction Failed.")


def database_connected():
    print("\nOK Database Connected Successfully.")


def database_closed():
    print("\nOK Database Connection Closed.")