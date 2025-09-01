import frappe
from erpnext.accounts.doctype.payment_entry.payment_entry import PaymentEntry


class CustomPaymentEntry(PaymentEntry):
    def validate(self):
        super().validate()
        self.custom_validate()

    def set_missing_values(self):
        if self.custom_loans_and_excpenses:
            # Skip party/party_type checks
            return super(PaymentEntry, self).set_missing_values()
        else:
            return super().set_missing_values()

    def custom_validate(self):
        if self.custom_loans_and_excpenses:
            self.party_type = None
            self.party = None
            self.unallocated_amount = self.paid_amount
            self.difference_amount = 0
            self.flags.ignore_mandatory = True
