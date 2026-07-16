-- Query Report: Pending Payment Requests
-- Purpose: Show approved custom requests that still do not have a Payment Request

SELECT
    req.name AS "Request ID:Link/Iqama Renewal Request:180",
    req.employee AS "Employee:Link/Employee:180",
    req.company AS "Company:Link/Company:220",
    req.amount AS "Amount:Currency:120",
    req.workflow_state AS "Workflow State:Data:130",
    req.creation AS "Created On:Datetime:160"
FROM
    `tabIqama Renewal Request` req
LEFT JOIN
    `tabPayment Request` pr
    ON pr.reference_doctype = 'Iqama Renewal Request'
    AND pr.reference_name = req.name
    AND pr.docstatus != 2
WHERE
    req.workflow_state = 'Approved'
    AND pr.name IS NULL
ORDER BY
    req.creation DESC;
