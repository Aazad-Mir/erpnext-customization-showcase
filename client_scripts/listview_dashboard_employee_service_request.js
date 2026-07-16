/*
ERPNext List View Dashboard Example

Purpose:
Add visual summary cards on a custom DocType list view.
This helps users quickly understand pending, approved, rejected, and payment-created records.

DocType:
Employee Service Request

This is a frontend-only showcase script.
*/

frappe.listview_settings['Employee Service Request'] = {
    onload(listview) {
        listview.page.add_inner_button(__('Refresh Dashboard'), () => {
            listview.refresh();
        });

        if (!document.getElementById('esr-dashboard-style')) {
            const style = document.createElement('style');
            style.id = 'esr-dashboard-style';
            style.textContent = `
                .esr-dashboard {
                    display: grid;
                    grid-template-columns: repeat(4, minmax(160px, 1fr));
                    gap: 12px;
                    margin: 12px 0 18px;
                }

                .esr-card {
                    background: #ffffff;
                    border: 1px solid #e5e7eb;
                    border-radius: 14px;
                    padding: 14px;
                    box-shadow: 0 6px 18px rgba(0,0,0,0.05);
                }

                .esr-card strong {
                    display: block;
                    font-size: 26px;
                    color: #111827;
                }

                .esr-card span {
                    color: #6b7280;
                    font-size: 13px;
                    font-weight: 600;
                }
            `;
            document.head.appendChild(style);
        }
    },

    refresh(listview) {
        frappe.call({
            method: 'frappe.client.get_count',
            args: {
                doctype: 'Employee Service Request'
            },
            callback(r) {
                const total = r.message || 0;
                const html = `
                    <div class="esr-dashboard">
                        <div class="esr-card"><strong>${total}</strong><span>Total Requests</span></div>
                        <div class="esr-card"><strong>Review</strong><span>Pending Approval</span></div>
                        <div class="esr-card"><strong>Approved</strong><span>Ready for Action</span></div>
                        <div class="esr-card"><strong>Paid</strong><span>Completed</span></div>
                    </div>
                `;

                $(listview.page.main).find('.esr-dashboard').remove();
                $(listview.page.main).prepend(html);
            }
        });
    }
};
