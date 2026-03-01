# sales_order.py
import frappe
from frappe.model.document import Document
from frappe.utils import nowdate

class SalesOrder(Document):

    def autoname(self):
        if not self.order_id:
            frappe.throw("Order ID is required")

        if frappe.db.exists(self.doctype, self.order_id):
            frappe.throw(f"Order ID {self.order_id} already exists")

        self.name = self.order_id

    def validate(self):
        if not self.item_list:
            frappe.throw("At least one item must be added in Item List.")

        for row in self.item_list:
            if not row.quantity or row.quantity <= 0:
                frappe.throw(
                    f"Please enter valid quantity for Item: {row.item_name}"
                )

    @frappe.whitelist()
    def confirm_order(self):
        if self.status == "Confirmed":
            frappe.throw("This order is already confirmed.")

        if "Sales Manager" not in frappe.get_roles():
            frappe.throw("Only Sales Manager can confirm this order.")

        for row in self.item_list:
            item_doc = frappe.get_doc("Item", row.item_name)
            if row.quantity > item_doc.stock_quantity:
                frappe.throw(
                    f"Not enough stock for Item {item_doc.item_name}. "
                    f"Available: {item_doc.stock_quantity}"
                )
            item_doc.stock_quantity -= row.quantity
            item_doc.save()

        self.status = "Confirmed"
        self.save()
        frappe.db.commit()

        # Send confirmation email directly (no queue)
        customer_email = frappe.db.get_value("Customer", self.customer, "email")
        if customer_email:
            frappe.sendmail(
                recipients=[customer_email],
                subject=f"Order {self.name} Confirmed",
                message=f"""
                    Dear {self.customer_name},<br><br>
                    Your Order <strong>{self.name}</strong> has been confirmed.<br>
                    Total Amount: <strong>{self.total_amount}</strong><br>
                    Estimated Delivery Date: <strong>{self.delivery_date}</strong><br><br>
                    Thank you.
                """,
                queue=False  # send directly
            )

        return "Order Confirmed Successfully"


# ---------------------------------------------------
# Standalone function for daily cancelled orders email
# ---------------------------------------------------
def send_cancelled_orders_email():
    cancelled_orders = frappe.get_all(
        "Sales Order",
        filters={"status": "Cancelled"},
        fields=["name", "customer", "total_amount", "modified"]
    )

    if not cancelled_orders:
        print("No cancelled orders found.")
        return

    # Build HTML table
    rows = ""
    for order in cancelled_orders:
        rows += f"""
        <tr>
            <td>{order['name']}</td>
            <td>{order['customer']}</td>
            <td>{order['total_amount']}</td>
            <td>{order['modified'].strftime('%d-%m-%Y %H:%M')}</td>
        </tr>
        """

    message = f"""
    <p>Dear Team,</p>
    <p>Here is the list of cancelled Sales Orders as of {nowdate()}:</p>
    <table border="1" cellpadding="5" cellspacing="0">
        <tr>
            <th>Order ID</th>
            <th>Customer</th>
            <th>Total Amount</th>
            <th>Last Modified</th>
        </tr>
        {rows}
    </table>
    """

    # For testing, send to your email directly
    recipients = ["vanavasamindusri@gmail.com"]

    if recipients:
        frappe.sendmail(
            recipients=recipients,
            subject=f"Daily Cancelled Sales Orders - {nowdate()}",
            message=message,
              # send immediately
        )
        print(f"Email sent directly to: {recipients}")