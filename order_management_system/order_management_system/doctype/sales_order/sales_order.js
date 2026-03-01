frappe.ui.form.on("Sales Order", {
 
    refresh: function(frm) {
        calculate_parent_total(frm);

        
        if (frm.doc.status !== "Confirmed" &&
            frappe.user.has_role("Sales Manager")) {

            frm.add_custom_button("Confirm", function() {

                frappe.call({
                    method: "confirm_order",
                    doc: frm.doc,
                    callback: function(r) {
                        if (!r.exc) {
                            frappe.msgprint("Order Confirmed Successfully");
                            frm.reload_doc();
                        }
                    }
                });

            }).addClass("btn-primary");
        }
    },

    item_list_add: function(frm) {
        calculate_parent_total(frm);
    },

    item_list_remove: function(frm) {
        calculate_parent_total(frm);
    }

});

frappe.ui.form.on("Sales Order Item", {

    quantity: function(frm, cdt, cdn) {
        calculate_row_total(frm, cdt, cdn);
    },

    rate_per_one_unit: function(frm, cdt, cdn) {
        calculate_row_total(frm, cdt, cdn);
    }

});

function calculate_row_total(frm, cdt, cdn) {

    let row = locals[cdt][cdn];

    row.total_amount = (row.quantity || 0) * (row.rate_per_one_unit || 0);

    frm.refresh_field("item_list");

    calculate_parent_total(frm);
}

function calculate_parent_total(frm) {

    let total = 0;

    (frm.doc.item_list || []).forEach(function(row) {
        total += row.total_amount || 0;
    });

    frm.set_value("total_amount", total);
}