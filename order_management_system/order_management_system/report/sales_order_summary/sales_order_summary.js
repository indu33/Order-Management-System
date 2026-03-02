// Copyright (c) 2026, Indusri Vanavasam and contributors
// For license information, please see license.txt

frappe.query_reports["Sales Order Summary"] = {
    "filters": [
        {
            "fieldname": "status",
            "label": "Status",
            "fieldtype": "Select",
            "options": "\nDraft\nConfirmed\nCancelled",
            "default": "Confirmed"
        },
        {
            "fieldname": "from_date",
            "label": "From Date",
            "fieldtype": "Date",
            "default": frappe.datetime.add_days(frappe.datetime.get_today(), -30)
        },
        {
            "fieldname": "to_date",
            "label": "To Date",
            "fieldtype": "Date",
            "default": frappe.datetime.get_today()
        }
    ]
};
