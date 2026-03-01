# Copyright (c) 2026, Indusri Vanavasam and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Customer(Document):

    def before_insert(self):
        
        if self.first_name and self.last_name:
            self.customer_name = f"{self.first_name} {self.last_name}"
        elif self.first_name:
            self.customer_name = self.first_name
        elif self.last_name:
            self.customer_name = self.last_name
