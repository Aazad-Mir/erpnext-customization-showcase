# Payment Request Integration Flow

## Flow

1. HR User creates custom request.
2. HR Manager reviews the request.
3. General Manager approves.
4. Accounts user clicks Create Payment Request.
5. Standard ERPNext Payment Request is created.
6. Finance creates Payment Entry based on company process.

## Key fields

| Source field | Target Payment Request field |
|---|---|
| doctype | reference_doctype |
| name | reference_name |
| company | company |
| employee | party |
| amount | grand_total |

## Controls

- Do not allow payment creation before approval.
- Do not allow duplicate Payment Requests.
- Keep reference fields filled for traceability.
