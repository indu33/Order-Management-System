# Copyright (c) 2026, Indusri Vanavasam and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class SalesOrder(Document):

    def autoname(self):
        if not self.order_id:
            frappe.throw("Order ID is required")

        if frappe.db.exists(self.doctype, self.order_id):
            frappe.throw(f"Order ID {self.order_id} already exists")

        self.name = self.order_id

    def validate(self):
        # Check if at least one item exists
        if not self.item_list:
            frappe.throw("At least one item must be added in Item List.")

        # Check quantity in each row
        for row in self.item_list:
            if not row.quantity or row.quantity <= 0:
                frappe.throw(
                    f"Please enter at least one quantity for Item: {row.item_name}"
                )