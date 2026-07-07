# Inventory Management System

## Project Overview

The Inventory Management System is a Python and SQLite based console application developed to manage inventory operations efficiently. It provides modules for product management, supplier management, purchases, sales, warehouses, reports, inventory tracking, and advanced Phase 6 features like batch management, supplier invoices, inventory reconciliation, and dashboards.

---

# Technologies Used

- Python 3
- SQLite3
- VS Code
- SQL

---

# Database

Database Name

```
inventory.db
```

---

# Project Modules

## Phase 1

### Product Management

- Add Product
- View Products
- Update Product
- Delete Product
- Search Product

### Supplier Management

- Add Supplier
- View Suppliers
- Update Supplier
- Delete Supplier
- Search Supplier

### Inventory Management

- Add Stock
- Reduce Stock
- Available Stock
- Low Stock Alert

---

## Phase 2

### Purchase Module

- Purchase Stock
- Purchase History
- Monthly Purchase Summary
- Supplier Purchase Summary
- Product Purchase Report

### Sales Module

- Sell Product
- Sales History
- Highest Selling Product
- Lowest Selling Product
- Monthly Sales Summary
- Daily Sales Summary
- Category Wise Sales Summary

---

## Phase 3

### Category Module

- Add Category
- View Category
- Update Category
- Delete Category
- Assign Category

### Transaction Module

- Purchase Transactions
- Sales Transactions
- Today's Transactions
- Complete Transaction History

### Activity Log

- View Activity
- Search Activity
- Today's Activity
- Clear Activity Log

---

## Phase 4

### Warehouse Management

- Add Warehouse
- View Warehouse
- Assign Product
- Warehouse Wise Stock

### Stock Transfer

- Transfer Stock
- Transfer History

### Product Return

- Return Product
- Return History

### Product Expiry

- Expiring Products
- Expired Products

### Reorder Management

- Reorder Required Products

---

## Phase 5

### Purchase Order Module

- Create Purchase Order
- View Purchase Orders
- Update Purchase Order Status
- Cancel Purchase Order

### Sales Order Module

- Create Sales Order
- View Sales Orders
- Update Sales Order Status

### Product Movement

- Product Movement Report
- Product Wise Movement
- Movement Type Report

### Search Module

- Search Product By Name
- Search Product By Category
- Search Product By Supplier
- Search Purchase Order
- Search Sales Order

### Reports

- Product Inventory Value
- Category Inventory Value
- Total Inventory Value
- Highest Value Products
- Lowest Value Products
- Supplier Reports

---

# Phase 6

## Batch Management

- Add Batch
- View Batch
- Update Batch
- Delete Batch
- Batch Wise Available Stock

---

## Supplier Invoice Module

- Add Invoice
- View Invoice
- Search Invoice
- Update Payment Status

---

## Product Return to Supplier

- Return Product To Supplier
- Capture Return Reason
- Update Inventory After Return
- Maintain Return History

---

## Inventory Reconciliation

- Compare Physical Stock
- Compare System Stock
- Record Stock Difference
- Update Inventory
- Maintain Reconciliation History

---

## Dashboard Enhancements

- Batch Wise Stock Summary
- Expiring Products
- Returned Products
- Pending Supplier Payments
- Products Requiring Stock Verification

---

## SQL Reports

- Batch Wise Product Report
- Supplier Invoice Summary
- Product Return Report
- Inventory Reconciliation Report
- Expiring Products Report
- Pending Supplier Payment Report

---

## Validation

- Product Validation
- Supplier Validation
- Duplicate Batch Validation
- Duplicate Invoice Validation
- Invoice Amount Validation
- Manufacturing Date Validation
- Expiry Date Validation
- Return Quantity Validation

---

## Exception Handling

- Invalid Product
- Invalid Supplier
- Invalid Invoice
- Invalid Batch
- Duplicate Records
- Database Errors
- Transaction Errors
- Unexpected Errors

---

# Database Tables

## Existing Tables

- Product
- Supplier
- Category
- Purchase
- Sales
- Warehouse
- Product_Warehouse
- Stock_Transfer
- Product_Return
- Inventory_Transaction
- Inventory_Audit
- Activity_Log

---

## Phase 5 Tables

- purchase_orders
- sales_orders
- product_movements

---

## Phase 6 Tables

- batches
- invoices
- supplier_returns
- inventory_reconciliation

---

# Project Flow

```
Main Menu
│
├── Product Management
├── Supplier Management
├── Inventory Management
├── Purchase Module
├── Sales Module
├── Category Module
├── Warehouse Management
├── Reports
├── Product Return
├── Purchase Orders
├── Sales Orders
├── Batch Management
├── Supplier Invoice
├── Inventory Reconciliation
├── Dashboard
└── SQL Reports
```

---

# Validation

- Product ID Validation
- Supplier ID Validation
- Batch Number Validation
- Invoice Validation
- Invoice Amount Validation
- Date Validation
- Return Quantity Validation

---

# Exception Handling

- SQLite Errors
- Integrity Errors
- Operational Errors
- Invalid Input
- Database Errors
- Unexpected Errors

---

# Features

- Console Based Application
- SQLite Database
- Modular Programming
- CRUD Operations
- Inventory Tracking
- Warehouse Management
- Batch Management
- Supplier Invoice Management
- Inventory Dashboard
- SQL Reporting
- Validation
- Exception Handling

---

# Developed Using

- Python
- SQLite
- SQL
- VS Code

---

# Author

Deepika Sennippan
