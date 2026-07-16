# Script Report Example: Employee Service Request Summary

import frappe


def execute(filters=None):
    columns = get_columns()
    data = get_data(filters or {})
    return columns, data


def get_columns():
    return [
        {"label": "Request Type", "fieldname": "request_type", "fieldtype": "Data", "width": 180},
        {"label": "Total Requests", "fieldname": "total", "fieldtype": "Int", "width": 130},
        {"label": "Approved", "fieldname": "approved", "fieldtype": "Int", "width": 120},
        {"label": "Pending", "fieldname": "pending", "fieldtype": "Int", "width": 120},
    ]


def get_data(filters):
    return frappe.db.sql(
        """
        SELECT
            request_type,
            COUNT(*) AS total,
            SUM(CASE WHEN workflow_state = 'Approved' THEN 1 ELSE 0 END) AS approved,
            SUM(CASE WHEN workflow_state NOT IN ('Approved', 'Rejected') THEN 1 ELSE 0 END) AS pending
        FROM `tabEmployee Service Request`
        GROUP BY request_type
        ORDER BY total DESC
        """,
        as_dict=True,
    )
