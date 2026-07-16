/*
ERPNext Client Script: Create Payment Request Button

Purpose:
Show a button only when the custom request is approved.
When clicked, it calls a server-side method that creates a standard ERPNext Payment Request.

Use case:
- Iqama Renewal Request
- Visa Payment Request
- Employee Service Request
- Any approved custom payment-related request

Important:
This is a sanitized portfolio example. Adjust field names before production use.
*/

frappe.ui.form.on('Iqama Renewal Request', {
    refresh(frm) {
        const is_approved = frm.doc.workflow_state === 'Approved';
        const is_saved = !frm.is_new();

        if (is_saved && is_approved) {
            frm.add_custom_button(__('Create Payment Request'), () => {
                frappe.call({
                    method: 'custom_app.api.payment_request.create_payment_request_from_custom_doc',
                    args: {
                        reference_doctype: frm.doc.doctype,
                        reference_name: frm.doc.name
                    },
                    freeze: true,
                    freeze_message: __('Creating Payment Request...'),
                    callback(r) {
                        if (r.message && r.message.name) {
                            frappe.msgprint({
                                title: __('Payment Request Created'),
                                message: __('Payment Request {0} has been created.', [r.message.name]),
                                indicator: 'green'
                            });

                            frappe.set_route('Form', 'Payment Request', r.message.name);
                        }
                    }
                });
            }, __('Actions'));
        }
    }
});
