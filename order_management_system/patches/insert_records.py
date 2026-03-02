# Patch: Insert sample customers and items
import frappe

def execute():
   
    sample_customers = [
        {
            "first_name": "John",
            "last_name": "Doe",
            "customer_name": "John Doe",
            "customer_type": "Individual",
            "email": "john.doe@example.com",
            "phone": "9876543210",
            "status": "Active"
        },
        {
            "first_name": "Alice",
            "last_name": "Smith",
            "customer_name": "Alice Smith",
            "customer_type": "Individual",
            "email": "alice.smith@example.com",
            "phone": "9123456780",
            "status": "Active"
        },
        {
            "first_name": "Acme",
            "last_name": "Corp",
            "customer_name": "Acme Corp",
            "customer_type": "Company",
            "email": "contact@acmecorp.com",
            "phone": "9112233445",
            "status": "Active"
        }
    ]

    for cust in sample_customers:
        if not frappe.db.exists("Customer", cust["customer_name"]):
            doc = frappe.get_doc({
                "doctype": "Customer",
                **cust
            })
            doc.insert(ignore_permissions=True)
            frappe.db.commit()

    
    sample_items = [
        {
            "item_name": "Red Brick",
            "item_code": "RED-BRICK-001",
            "quality": "High",
            "price": 5.0,
            "stock_quantity": 1000,
            "description": "Standard red brick for construction"
        },
        {
            "item_name": "Cement 50kg",
            "item_code": "CEMENT-50KG",
            "quality": "Premium",
            "price": 350.0,
            "stock_quantity": 500,
            "description": "Portland cement 50kg bag"
        },
        {
            "item_name": "Sand",
            "item_code": "SAND-001",
            "quality": "Fine",
            "price": 50.0,
            "stock_quantity": 2000,
            "description": "River sand for construction"
        }
    ]

    for item in sample_items:
        if not frappe.db.exists("Item", item["item_code"]):
            doc = frappe.get_doc({
                "doctype": "Item",
                **item
            })
            doc.insert(ignore_permissions=True)
            frappe.db.commit()
    item_list = frappe.get_all("Item", fields=["item_name", "item_code", "price"])
    frappe.cache().set_value("item_list", item_list)        

    print("Patch executed: Sample customers and items inserted.")