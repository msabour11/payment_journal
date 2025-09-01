frappe.ui.form.on("Payment Entry", {
  custom_loans_and_excpenses(frm) {
    if (frm.doc.custom_loans_and_excpenses) {
      frm.set_query("paid_from", () => ({
        filters: {}, // No filters = show all accounts
      }));
      frm.set_query("paid_to", () => ({
        filters: {}, // Same here
      }));

      frm.set_value("party_type", null);
    }
  },
});
