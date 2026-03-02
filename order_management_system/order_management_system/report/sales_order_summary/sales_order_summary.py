# Copyright (c) 2026, Indusri Vanavasam and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import flt

def execute(filters=None):
    if filters is None:
        filters = {}

    columns = [
        {"label": "Order ID", "fieldname": "order_id", "fieldtype": "Data", "width": 120},
        {"label": "Customer", "fieldname": "customer", "fieldtype": "Link", "options": "Customer", "width": 150},
        {"label": "Customer Name", "fieldname": "customer_name", "fieldtype": "Data", "width": 150},
        {"label": "Customer Email", "fieldname": "customer_email", "fieldtype": "Data", "width": 200},
        {"label": "Order Date", "fieldname": "order_date", "fieldtype": "Date", "width": 100},
        {"label": "Delivery Date", "fieldname": "delivery_date", "fieldtype": "Date", "width": 100},
        {"label": "Status", "fieldname": "status", "fieldtype": "Data", "width": 100},
        {"label": "Total Amount", "fieldname": "total_amount", "fieldtype": "Currency", "width": 120},
    ]

    # Build filters for frappe.get_all
    so_filters = {}
    if filters.get("status"):
        so_filters["status"] = filters.get("status")
    if filters.get("from_date"):
        so_filters["order_date"] = [">=", filters.get("from_date")]
    if filters.get("to_date"):
        so_filters["order_date"] = ["<=", filters.get("to_date")]

    data = []

    sales_orders = frappe.get_all(
        "Sales Order",
        fields=[
            "name as order_id",
            "customer",
            "customer_name",
            "customer_email",
            "order_date",
            "delivery_date",
            "status"
        ],
        filters=so_filters,
        order_by="modified desc"
    )

    for so in sales_orders:
        # Fetch child table items
        items = frappe.get_all(
            "Sales Order Item",
            fields=["quantity", "rate_per_one_unit", "total_amount"],
            filters={"parent": so.order_id}
        )
        so["total_amount"] = sum(flt(item.total_amount) for item in items)
        data.append(so)

    return columns, data
