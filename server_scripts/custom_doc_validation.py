"""
Frappe Document Validation Example

Purpose:
Demonstrate clean validation logic for a payment-related custom DocType.

This sample validates:
- Company is selected
- Employee is selected
- Amount is positive
- Request date is present
"""

import frappe
from frappe import _


def validate_payment_request_source(doc, method=None):
    if not doc.company:
        frappe.throw(_('Company is required.'))

    if not doc.employee:
        frappe.throw(_('Employee is required.'))

    if not doc.amount or doc.amount <= 0:
        frappe.throw(_('Amount must be greater than zero.'))

    if not doc.request_date:
        frappe.throw(_('Request Date is required.'))


def before_submit(doc, method=None):
    if doc.workflow_state != 'Approved':
        frappe.throw(_('Only approved documents can be submitted.'))
