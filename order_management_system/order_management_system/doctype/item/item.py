# item.py
import frappe
from frappe.model.document import Document

class Item(Document):

    def validate(self):
        # Send email if stock is less than 10
        if self.stock_quantity is not None and self.stock_quantity < 10:
            self.send_low_stock_email()

    def send_low_stock_email(self):
        # Get all Sales Manager emails from Has Role table
        sales_managers = frappe.get_all(
            "Has Role",
            filters={
                "role": "Sales Manager",
                "parenttype": "User",
                "parentfield": "roles"
            },
            fields=["parent as user"]
        )

        recipients = []
        for r in sales_managers:
            email = frappe.db.get_value("User", r.user, "email")
            if email:
                recipients.append(email)

        # If no recipients found, exit
        if not recipients:
            return

        # Build email content
        message = f"""
        Dear Sales Manager,<br><br>
        The item <strong>{self.item_name}</strong> has low stock.<br>
        Current stock quantity: <strong>{self.stock_quantity}</strong><br><br>
        Please restock soon.<br>
        Thank you.
        """

        # Send email directly
        frappe.sendmail(
            recipients=recipients,
            subject=f"Low Stock Alert: {self.item_name}",
            message=message,
            reference_doctype="Item",
            reference_name=self.name
        )