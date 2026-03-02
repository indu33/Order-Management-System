# Order Management System (Frappe App)

## Project Overview

The **Order Management System** is a custom Frappe application designed as a mini ERP solution for managing brick sales operations.

This project models a real-world business workflow where customers place orders for different brick types, and inventory levels are automatically updated when orders are confirmed. The system also includes role-based controls, automation, reporting, and performance optimizations.

---

## App Installation

```bash
cd ~/project-management
bench new-app order_management_system
bench new_site order.management
bench --site order.management install-app order_management_system
```

---

## Doctypes Created

1. Customer
2. Item
3. Sales Order
4. Sales Order Item

---

## Server-Side Logic

### Customer (`customer.py`)

* Automatically generates the full customer name using first and last names before insertion.

### Item (`item.py`)

* Sends an email notification to the Sales Manager when stock falls below 10 units.

### Sales Order (`sales_order.py`)

* Automatic naming with duplicate prevention
* Validation for items and quantities
* Role-based order confirmation
* Stock verification and automatic deduction
* Logging of confirmation events
* Email notifications
* Daily cancelled orders reporting

---

## Client Script (`sales_order.js`)

* Automatically calculates totals when the form loads
* Displays the Confirm button only for Sales Manager or Admin roles
* Row total calculation: `quantity × rate`
* Parent total calculated as the sum of all rows
* Validation using `frappe.throw` when quantity is empty

---

## Workflow

Draft → Confirmed → Cancelled

Only users with the Sales Manager role are allowed to confirm orders. 

<img width="1395" height="859" alt="Screenshot 2026-03-02 115955" src="https://github.com/user-attachments/assets/0a3cfdc5-eb70-4244-b376-b308f2ac1f85" />


---

## User Permissions

Role-based access control is implemented to ensure that only authorized users can confirm orders and perform restricted actions.

<img width="1319" height="844" alt="Screenshot 2026-03-02 120110" src="https://github.com/user-attachments/assets/ec3d1d9b-bcc2-4739-94cb-7ce617e8edfa" />

---

## REST API

**Get all confirmed orders**

```
api/method/order_management_system.api.get_orders
```

**Get orders filtered by date**

```
api/method/order_management_system.api.get_orders?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD
```

---

## Email Automation

* Low stock alerts

  <img width="1414" height="592" alt="image" src="https://github.com/user-attachments/assets/013a5007-2276-4d87-996c-9fb96f9bc0cf" />

  
* Customer order confirmation emails

  <img width="1398" height="589" alt="image" src="https://github.com/user-attachments/assets/483b03b4-89ea-4167-be33-879bb99886df" />


  

---

## Background Jobs

Background jobs are implemented using `enqueue`.
When a manager confirms an order, an email notification is sent asynchronously.

---

## Hooks

A scheduler task is configured to send daily email notifications containing cancelled orders.

<img width="1177" height="279" alt="image" src="https://github.com/user-attachments/assets/f832d1fa-180f-4265-bbf6-49cbdc3a07ee" />

---

## Reports

### Script Report

**Sales Order Summary**
Includes filters for date range and status.

<img width="1861" height="641" alt="image" src="https://github.com/user-attachments/assets/652d5b77-66f7-44eb-af77-478b27f89093" />


### Query Report

**Sales Orders by Status**
Displays grouped order counts based on status.

<img width="894" height="409" alt="image" src="https://github.com/user-attachments/assets/7159722e-2f27-4dc1-ad8b-961a3ea213b5" />


---

## Dashboard Chart

A pie chart was created using the query report to visualize order distribution by status.

<img width="928" height="738" alt="image" src="https://github.com/user-attachments/assets/09555753-fe84-457e-9860-08633ef14e6f" />


---

## Patches

Patches were implemented to update the Item list and Customer list.

### Item List Before Patches

<img width="1536" height="751" alt="Screenshot 2026-03-02 095845" src="https://github.com/user-attachments/assets/4a977667-ea6c-4929-a9d1-89c9c8a1a9ed" />

### Item List After Patches

<img width="1495" height="648" alt="image" src="https://github.com/user-attachments/assets/decf5041-5352-4498-85a8-416a08305272" />

### Customer List Before Patches

<img width="1540" height="752" alt="Screenshot 2026-03-02 095813" src="https://github.com/user-attachments/assets/0eb04627-501c-442b-8a4b-e722ff609710" />

### Customer List After Patches

<img width="1594" height="805" alt="image" src="https://github.com/user-attachments/assets/9c6ce83e-8603-4c93-8655-50a11c7430fc" />

---

## Caching

Caching is implemented to improve performance and reduce repetitive database queries.
It is used in patches to fetch frequently accessed lists more efficiently.

---

## Logging

Logging is implemented to track important system events for monitoring and debugging purposes.
For example, logs are recorded in `sales_order.py` whenever an order is confirmed.



