import frappe

def send_email(sales_order_name):

    doc = frappe.get_doc("Sales Order", sales_order_name)

    if not doc.customer:
        return

    # Get customer email safely
    customer_email = frappe.db.get_value(
        "Customer",
        doc.customer,
        "email"
    )

    if not customer_email:
        frappe.log_error(
            f"No email found for customer {doc.customer}",
            "Sales Order Email Error"
        )
        return

    frappe.sendmail(
    recipients=[customer_email],
    subject=f"Order {doc.name} Confirmed",
    message=f"""
    Dear {doc.customer_name},<br><br>
    Your Order <strong>{doc.name}</strong> has been confirmed.<br>
    Total Amount: <strong>{doc.total_amount}</strong><br>
    Estimated Delivery Date: <strong>{doc.delivery_date}</strong><br><br>
    Thank you.
    """,
    reference_doctype="Sales Order",
    reference_name=doc.name
)
