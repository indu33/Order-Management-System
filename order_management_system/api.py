import frappe
from frappe import _

@frappe.whitelist(allow_guest=False)
def get_orders(start_date=None, end_date=None):
    try:
        filters = {"status": "Confirmed"}  

        
        if start_date and end_date:
            filters["creation"] = ["between", [start_date, end_date]]

        
        orders = frappe.get_all(
            "Sales Order",
            filters=filters,
            fields=["name", "customer", "customer_name","customer_email", "total_amount", "creation","status","order_date","delivery_date"],
            order_by="creation desc"
        )

        
        for order in orders:
            items = frappe.get_all(
                "Sales Order Item",
                filters={"parent": order.name},
                fields=[ "item_name", "quantity", "rate_per_one_unit", "total_amount"]
            )
            order["items"] = items

        return {"status": "success", "data": orders}

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "get_orders API Error")
        return {"status": "error", "message": str(e)}