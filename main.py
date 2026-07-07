from models import create_tables
from database import create_phase5_tables

import dashboard as dashboard_module
import purchase as purchase_module
import reconciliation as reconciliation_module
import reports as reports_module
import returns as returns_module
import sales as sales_module
import supplier_return as supplier_return_module

from crud import *

from purchase import *

from sales import *

from reports import *

from category import *

from transaction import *

from logger import *

from warehouse import *

from transfer import *

from returns import *

from batch import *

from invoice import *

from supplier_return import *

from reconciliation import *

from dashboard import *

from purchase import (
    create_purchase_order,
    view_purchase_orders,
    update_purchase_order_status,
    cancel_purchase_order
)

from sales import (
    create_sales_order,
    view_sales_orders,
    update_sales_order_status
)

from reports import (
    product_inventory_value_report,
    category_inventory_value_report,
    total_inventory_value_report,
    highest_value_products_report,
    lowest_value_products_report,
    total_orders_per_supplier,
    supplier_order_status_report,
    supplier_performance_summary,
    product_movement_report,
    product_wise_movement_report,
    movement_type_report
)

from search import (
    search_product_by_name,
    search_product_by_category,
    search_product_by_supplier,
    search_purchase_order,
    search_sales_order
)




# ===========================================================
# CREATE DATABASE TABLES
# ===========================================================

create_tables()
create_phase5_tables()

print("\n========================================")
print(" INVENTORY MANAGEMENT SYSTEM STARTED ")
print("========================================")


# ===========================================================
# MAIN MENU
# ===========================================================

while True:

    print("\n========================================")
    print("      INVENTORY MANAGEMENT SYSTEM")
    print("========================================")
    print("1. Product Management")
    print("2. Supplier Management")
    print("3. Inventory Management")
    print("4. Purchase Module")
    print("5. Sales Module")
    print("6. Category Module")
    print("7. Transaction History")
    print("8. Activity Log")
    print("9. Reports")
    print("10. Inventory Dashboard")
    print("11. Warehouse Management")
    print("12. Stock Transfer")
    print("13. Product Return")
    print("14. Product Expiry")
    print("15. Reorder Management")
    print("16. Phase 5  and 6 Modules")
    print("17. Exit")
    choice = input("\nEnter Your Choice : ")


    if choice == "1":


        while True:

                print("\n========== PRODUCT MANAGEMENT ==========")
                print("1. Add Product")
                print("2. View Products")
                print("3. Update Product")
                print("4. Delete Product")
                print("5. Search Product")
                print("6. Back")

                ch = input("Enter Choice : ")

                if ch == "1":

                    add_product()

                elif ch == "2":

                    view_products()

                elif ch == "3":

                    update_product()

                elif ch == "4":

                    delete_product()

                elif ch == "5":

                    search_product()

                elif ch == "6":

                    break

                else:

                    print("Invalid Choice")


    # ===========================================================
    # SUPPLIER MANAGEMENT
    # ===========================================================

    elif choice == "2":

            while True:

                print("\n========== SUPPLIER MANAGEMENT ==========")
                print("1. Add Supplier")
                print("2. View Suppliers")
                print("3. Update Supplier")
                print("4. Delete Supplier")
                print("5. Search Supplier")
                print("6. Back")

                ch = input("Enter Choice : ")

                if ch == "1":

                    add_supplier()

                elif ch == "2":

                    view_suppliers()

                elif ch == "3":

                    update_supplier()

                elif ch == "4":

                    delete_supplier()

                elif ch == "5":

                    search_supplier()

                elif ch == "6":

                    break

                else:

                    print("Invalid Choice")


    # ===========================================================
    # INVENTORY MANAGEMENT
    # ===========================================================

    elif choice == "3":

            while True:

                print("\n========== INVENTORY MANAGEMENT ==========")
                print("1. Add Stock")
                print("2. Reduce Stock")
                print("3. Available Stock")
                print("4. Low Stock Alert")
                print("5. Back")

                ch = input("Enter Choice : ")

                if ch == "1":

                    add_stock()

                elif ch == "2":

                    reduce_stock()

                elif ch == "3":

                    available_stock()

                elif ch == "4":

                    low_stock_alert()

                elif ch == "5":

                    break

                else:

                    print("Invalid Choice")


    # ===========================================================
    # PURCHASE MODULE
    # ===========================================================

    elif choice == "4":

            while True:

                print("\n========== PURCHASE MODULE ==========")
                print("1. Purchase Stock")
                print("2. Purchase History")
                print("3. Monthly Purchase Summary")
                print("4. Supplier Purchase Summary")
                print("5. Most Purchased Products")
                print("6. Product Purchase Report")
                print("7. Back")

                ch = input("Enter Choice : ")

                if ch == "1":

                    purchase_stock()

                elif ch == "2":

                    view_purchase_history()

                elif ch == "3":

                    purchase_module.monthly_purchase_summary()

                elif ch == "4":

                    purchase_module.supplier_purchase_summary()

                elif ch == "5":

                    most_purchased_products()

                elif ch == "6":

                    purchase_report_by_product()

                elif ch == "7":

                    break

                else:

                    print("Invalid Choice")


    # ===========================================================
    # SALES MODULE
    # ===========================================================

    elif choice == "5":

            while True:

                print("\n========== SALES MODULE ==========")
                print("1. Sell Product")
                print("2. Sales History")
                print("3. Highest Selling Product")
                print("4. Lowest Selling Product")
                print("5. Monthly Sales Summary")
                print("6. Daily Sales Summary")
                print("7. Category Wise Sales")
                print("8. Back")

                ch = input("Enter Choice : ")

                if ch == "1":

                    sell_product()

                elif ch == "2":

                    view_sales_history()

                elif ch == "3":

                    sales_module.highest_selling_product()

                elif ch == "4":

                    sales_module.lowest_selling_product()

                elif ch == "5":

                    sales_module.monthly_sales_summary()

                elif ch == "6":

                    sales_module.daily_sales_summary()

                elif ch == "7":

                    sales_module.category_wise_sales_summary()

                elif ch == "8":

                    break

                else:

                    print("Invalid Choice")


    # ===========================================================
    # CATEGORY MANAGEMENT
    # ===========================================================

    elif choice == "6":

            while True:

                print("\n========== CATEGORY MANAGEMENT ==========")
                print("1. Add Category")
                print("2. View Categories")
                print("3. Update Category")
                print("4. Delete Category")
                print("5. Assign Category")
                print("6. Back")

                ch = input("Enter Choice : ")

                if ch == "1":

                    add_category()

                elif ch == "2":

                    view_categories()

                elif ch == "3":

                    update_category()

                elif ch == "4":

                    delete_category()

                elif ch == "5":

                    assign_category()

                elif ch == "6":

                    break

                else:

                    print("Invalid Choice")
    # ===========================================================
    # TRANSACTION HISTORY
    # ===========================================================

    elif choice == "7":

            while True:

                print("\n========== TRANSACTION HISTORY ==========")
                print("1. View All Transactions")
                print("2. Purchase Transactions")
                print("3. Sales Transactions")
                print("4. Today's Transactions")
                print("5. Back")

                ch = input("Enter Choice : ")

                if ch == "1":

                    transaction_history()

                elif ch == "2":

                    purchase_transactions()

                elif ch == "3":

                    sales_transactions()

                elif ch == "4":

                    today_transactions()

                elif ch == "5":

                    break

                else:

                    print("Invalid Choice")


    # ===========================================================
    # ACTIVITY LOG
    # ===========================================================

    elif choice == "8":

            while True:

                print("\n========== ACTIVITY LOG ==========")
                print("1. View Activity Log")
                print("2. Today's Activity")
                print("3. Search Activity")
                print("4. Clear Activity Log")
                print("5. Back")

                ch = input("Enter Choice : ")

                if ch == "1":

                    view_activity_log()

                elif ch == "2":

                    today_activity()

                elif ch == "3":

                    search_activity()

                elif ch == "4":

                    clear_activity_log()

                elif ch == "5":

                    break

                else:

                    print("Invalid Choice")


    # ===========================================================
    # REPORTS
    # ===========================================================

    elif choice == "9":

            while True:

                print("\n========== REPORTS ==========")
                print("1. Inventory Dashboard")
                print("2. Low Stock Products")
                print("3. Product Stock Summary")
                print("4. Supplier Wise Products")
                print("5. Top 5 Selling Products")
                print("6. Product Status Summary")
                print("7. Monthly Inventory Movement")
                print("8. Supplier Purchase History")
                print("9. Warehouse Inventory")
                print("10. Category Stock")
                print("11. Supplier Purchase Report")
                print("12. Product Return Summary")
                print("13. Daily Inventory Transactions")
                print("14. Low Stock Alerts")
                print("15. Out of Stock")
                print("16. Reorder Alerts")
                print("17. Recently Added Products")
                print("18. Warehouse Product Count")
                print("19. Maximum Stock Product")
                print("20. Minimum Stock Product")
                print("21. Top 5 Suppliers")
                print("22. Monthly Return Report")
                print("23. Inventory Movement Report")
                print("24. Back")

                ch = input("Enter Choice : ")

                if ch == "1":

                    inventory_dashboard()

                elif ch == "2":

                    low_stock_products()

                elif ch == "3":

                    product_stock_summary()

                elif ch == "4":

                    supplier_wise_products()

                elif ch == "5":

                    top_selling_products()

                elif ch == "6":

                    product_status_summary()

                elif ch == "7":

                    monthly_inventory_movement()

                elif ch == "8":

                    supplier_purchase_history()

                elif ch == "9":
                    warehouse_inventory_report()

                elif ch == "10":
                    category_stock_report()

                elif ch == "11":
                    supplier_purchase_report()

                elif ch == "12":
                    return_summary_report()

                elif ch == "13":
                    daily_inventory_transactions()

                elif ch == "14":
                    low_stock_alert_report()

                elif ch == "15":
                     out_of_stock_report()

                elif ch == "16":
                     reorder_alert_report()

                elif ch == "17":
                    recently_added_products()

                elif ch == "18":

                    warehouse_product_count()

                elif ch == "19":    

                     maximum_stock_product()

                elif ch == "20":

                    minimum_stock_product()

                elif ch == "21":

                    top5_suppliers()

                elif ch == "22":

                    monthly_return_report()

                elif ch == "23":

                    inventory_movement_report()

                elif ch == "24":

                    break

                else:

                    print("Invalid Choice")


    # ===========================================================
    # INVENTORY DASHBOARD
    # ===========================================================

    elif choice == "10":
            inventory_dashboard()


    # ===========================================================
    # WAREHOUSE MANAGEMENT
    # ===========================================================

    elif choice == "11":

            while True:

                print("\n========== WAREHOUSE MANAGEMENT ==========")
                print("1. Add Warehouse")
                print("2. View Warehouses")
                print("3. Assign Product To Warehouse")
                print("4. Warehouse Wise Stock")
                print("5. Back")

                ch = input("Enter Choice : ")

                if ch == "1":

                    add_warehouse()

                elif ch == "2":

                    view_warehouses()

                elif ch == "3":

                    assign_product_to_warehouse()

                elif ch == "4":

                    warehouse_wise_stock()

                elif ch == "5":

                    break

                else:

                    print("Invalid Choice")


    # ===========================================================
    # STOCK TRANSFER
    # ===========================================================

    elif choice == "12":

            while True:

                print("\n========== STOCK TRANSFER ==========")
                print("1. Transfer Stock")
                print("2. Transfer History")
                print("3. Back")

                ch = input("Enter Choice : ")

                if ch == "1":
                    transfer_stock()

                elif ch == "2":
                    view_transfer_history()

                elif ch == "3":
                    break

                else:
                    print("Invalid Choice")
    # ===========================================================
    # PRODUCT EXPIRY
    # ===========================================================

    elif choice == "14":

            while True:

                print("\n========== PRODUCT EXPIRY ==========")
                print("1. Products Near Expiry")
                print("2. Expired Products")
                print("3. Back")

                ch = input("Enter Choice : ")

                if ch == "1":

                    reports_module.products_near_expiry()

                elif ch == "2":

                    reports_module.expired_products()

                elif ch == "3":

                    break

                else:

                    print("Invalid Choice")


    # ===========================================================
    # PRODUCT RETURN
    # ===========================================================

    elif choice == "13":

            while True:

                print("\n========== PRODUCT RETURN ==========")
                print("1. Return Product")
                print("2. Return History")
                print("3. Back")

                ch = input("Enter Choice : ")

                if ch == "1":
                    returns_module.return_product()

                elif ch == "2":
                    returns_module.return_history()

                elif ch == "3":
                    break

                else:
                    print("Invalid Choice")


    # ===========================================================
    # REORDER MANAGEMENT
    # ===========================================================

    elif choice == "15":

        reorder_required()

    
# ===========================================================
# PHASE 5 MODULES
# ===========================================================


    elif choice == "16":

            while True:

                print("========== PHASE 5 & PHASE 6 ==========")

                print("1. Create Purchase Order")
                print("2. View Purchase Orders")
                print("3. Update Purchase Order Status")
                print("4. Cancel Purchase Order")

                print("5. Create Sales Order")
                print("6. View Sales Orders")
                print("7. Update Sales Order Status")

                print("8. Product Inventory Value Report")
                print("9. Category Inventory Value Report")
                print("10. Total Inventory Value Report")
                print("11. Highest Value Products")
                print("12. Lowest Value Products")

                print("13. Total Orders Per Supplier")
                print("14. Supplier Order Status Report")
                print("15. Supplier Performance Summary")

                print("16. Product Movement Report")
                print("17. Product Wise Movement Report")
                print("18. Movement Type Report")

                print("19. Search Product By Name")
                print("20. Search Product By Category")
                print("21. Search Product By Supplier")
                print("22. Search Purchase Order")
                print("23. Search Sales Order")

                # ---------------- Phase 6 ----------------

                print("24. Batch Management")
                print("25. Supplier Invoice")
                print("26. Supplier Return")
                print("27. Inventory Reconciliation")
                print("28. Dashboard")
                print("29. Phase 6 Reports")

                print("30. Back")
                ch = input("Enter Choice : ")

                if ch == "1":
                    create_purchase_order()

                elif ch == "2":
                    view_purchase_orders()

                elif ch == "3":
                    update_purchase_order_status()

                elif ch == "4":
                    cancel_purchase_order()

                elif ch == "5":
                    create_sales_order()

                elif ch == "6":
                    view_sales_orders()

                elif ch == "7":
                    update_sales_order_status()

                elif ch == "8":
                    product_inventory_value_report()

                elif ch == "9":
                    category_inventory_value_report()

                elif ch == "10":
                    total_inventory_value_report()

                elif ch == "11":
                    highest_value_products_report()

                elif ch == "12":
                    lowest_value_products_report()

                elif ch == "13":
                    total_orders_per_supplier()

                elif ch == "14":
                    supplier_order_status_report()

                elif ch == "15":
                    supplier_performance_summary()

                elif ch == "16":
                    product_movement_report()

                elif ch == "17":
                    product_wise_movement_report()

                elif ch == "18":
                    movement_type_report()

                elif ch == "19":
                    search_product_by_name()

                elif ch == "20":
                    search_product_by_category()

                elif ch == "21":
                    search_product_by_supplier()

                elif ch == "22":
                    search_purchase_order()

                elif ch == "23":
                    search_sales_order()

                elif ch == "24":

                    while True:

                        print("\n========== BATCH MANAGEMENT ==========")
                        print("1. Add Batch")
                        print("2. View Batch")
                        print("3. Update Batch")
                        print("4. Delete Batch")
                        print("5. Batch Wise Stock")
                        print("6. Back")

                        batch_choice = input("Enter Choice : ")

                        if batch_choice == "1":
                            add_batch()

                        elif batch_choice == "2":
                            view_batches()

                        elif batch_choice == "3":
                            update_batch()

                        elif batch_choice == "4":
                            delete_batch()

                        elif batch_choice == "5":
                            batch_wise_stock()

                        elif batch_choice == "6":
                            break

                        else:
                            print("Invalid Choice")

                elif ch == "25":

                     while True:

                            print("\n========== SUPPLIER INVOICE ==========")
                            print("1. Add Invoice")
                            print("2. View Invoice")
                            print("3. Search Invoice")
                            print("4. Update Payment Status")
                            print("5. Back")

                            invoice_choice = input("Enter Choice : ")

                            if invoice_choice == "1":
                                add_invoice()

                            elif invoice_choice == "2":
                                view_invoice()

                            elif invoice_choice == "3":
                                search_invoice()

                            elif invoice_choice == "4":
                                update_payment_status()

                            elif invoice_choice == "5":
                                break

                            else:
                                    print("Invalid Choice")

                elif ch == "26":

                    while True:

                        print("\n========== SUPPLIER RETURN ==========")
                        print("1. Return Product")
                        print("2. Return History")
                        print("3. Back")

                        return_choice = input("Enter Choice : ")

                        if return_choice == "1":
                            supplier_return_module.return_product()

                        elif return_choice == "2":
                            supplier_return_module.view_return_history()

                        elif return_choice == "3":
                            break

                        else:
                            print("Invalid Choice")

                elif ch == "27":
                    while True:

                        print("\n========== INVENTORY RECONCILIATION ==========")
                        print("1. Compare Stock")
                        print("2. Update Inventory")
                        print("3. View Reconciliation History")
                        print("4. Back")

                        recon_choice = input("Enter Choice : ")

                        if recon_choice == "1":
                            reconciliation_module.compare_stock()

                        elif recon_choice == "2":
                            reconciliation_module.update_inventory()

                        elif recon_choice == "3":
                            reconciliation_module.reconciliation_history()

                        elif recon_choice == "4":
                            break

                        else:
                            print("Invalid Choice")  

                elif ch == "28":
                

                    while True:

                        print("\n========== PHASE 6 DASHBOARD ==========")
                        print("1. Batch Stock Summary")
                        print("2. Expiring Products")
                        print("3. Returned Products")
                        print("4. Pending Supplier Payments")
                        print("5. Stock Verification")
                        print("6. Back")

                        dash_choice = input("Enter Choice : ")

                        if dash_choice == "1":
                            dashboard_module.batch_stock_summary()

                        elif dash_choice == "2":
                            dashboard_module.expiring_products()

                        elif dash_choice == "3":
                            dashboard_module.returned_products()

                        elif dash_choice == "4":
                            dashboard_module.pending_supplier_payments()

                        elif dash_choice == "5":
                            dashboard_module.stock_verification()

                        elif dash_choice == "6":
                            break

                        else:
                            print("Invalid Choice") 

                elif ch == "29":
                    while True:

                        print("\n========== PHASE 6 REPORTS ==========")
                        print("1. Batch Product Report")
                        print("2. Supplier Invoice Report")
                        print("3. Product Return Report")
                        print("4. Inventory Reconciliation Report")
                        print("5. Expiring Products Report")
                        print("6. Pending Supplier Payment Report")
                        print("7. Back")

                        report_choice = input("Enter Choice : ")

                        if report_choice == "1":
                            batch_product_report()

                        elif report_choice == "2":
                            supplier_invoice_report()

                        elif report_choice == "3":
                            product_return_report()

                        elif report_choice == "4":
                            inventory_reconciliation_report()

                        elif report_choice == "5":
                            expiring_products_report()


                        elif report_choice == "6":
                            pending_supplier_payment_report()

                        elif report_choice == "7":
                            break

                        else:
                            print("Invalid Choice")      

                elif ch == "30":
                    break

                else:
                    print("Invalid Choice")


#--------------------------------------------------------------------
#   EXIT
#-----------------------------------------------------------------------
    elif choice == "17":

        print("\n========================================")
        print("THANK YOU FOR USING")
        print("INVENTORY MANAGEMENT SYSTEM")
        print("========================================")

        break

    else:

        print("Invalid Choice")
