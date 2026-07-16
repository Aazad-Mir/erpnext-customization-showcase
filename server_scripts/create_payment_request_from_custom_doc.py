"""
Frappe Server Method: Create Payment Request from Custom Doc

Purpose:
Create a standard ERPNext Payment Request from an approved custom document.

This is a sanitized portfolio example. Field names may need adjustment
before use in a production ERPNext site.
"""

import frappe
from frappe import _
from frappe.utils import nowdate


@frappe.whitelist()
def create_payment_request_from_custom_doc(reference_doctype: str, reference_name: str):
    """Create Payment Request using a custom document as reference."""

    if not reference_doctype or not reference_name:
        frappe.throw(_('Reference Doctype and Reference Name are required.'))

    source_doc = frappe.get_doc(reference_doctype, reference_name)

    if getattr(source_doc, 'workflow_state', None) != 'Approved':
        frappe.throw(_('Payment Request can only be created after approval.'))

    existing = frappe.db.exists(
        'Payment Request',
        {
            'reference_doctype': reference_doctype,
            'reference_name': reference_name,
            'docstatus': ['!=', 2]
        }
    )

    if existing:
        frappe.throw(_('Payment Request already exists: {0}').format(existing))

    amount = (
        getattr(source_doc, 'grand_total', None)
        or getattr(source_doc, 'amount', None)
        or getattr(source_doc, 'total_amount', None)
    )

    if not amount:
        frappe.throw(_('Amount is missing in the source document.'))

    payment_request = frappe.new_doc('Payment Request')
    payment_request.payment_request_type = 'Outward'
    payment_request.transaction_date = nowdate()
    payment_request.company = source_doc.company
    payment_request.party_type = getattr(source_doc, 'party_type', 'Employee')
    payment_request.party = getattr(source_doc, 'party', None) or getattr(source_doc, 'employee', None)
    payment_request.reference_doctype = reference_doctype
    payment_request.reference_name = reference_name
    payment_request.grand_total = amount
    payment_request.custom_remarks = f'Created from {reference_doctype}: {reference_name}'

    payment_request.insert(ignore_permissions=False)

    return {
        'name': payment_request.name,
        'doctype': payment_request.doctype
    }
