# ERPNext Customization Showcase

![ERPNext Customization Showcase](assets/banner.svg)

A professional showcase of ERPNext / Frappe customizations created with **sanitized demo examples**.  
This repository is designed to show practical ERPNext capability without exposing any company data.

## Why this repository exists

Hiring managers often want proof that a candidate can do more than basic ERP support. This repo demonstrates practical ERPNext work across:

- Custom DocTypes
- Client Scripts
- Server Scripts
- Approval Workflows
- Query Reports
- Script Reports
- Print Formats
- Payment Request integrations
- Role-based user experience
- End-user training guides

## Business problems demonstrated

| Area | Example | Business value |
|---|---|---|
| HR Services | Employee Service Request | Better request tracking and approval follow-up |
| Government Payments | Iqama Renewal Request | Controlled request-to-payment process |
| Finance | Payment Request Helper | Faster payment creation with correct references |
| Management | Approval Workflow | Clear approval ownership and status tracking |
| Reporting | Pending Payment Report | Visibility for finance and management |
| Training | End-user Guides | Reduced support dependency and better adoption |

## Repository structure

```text
erpnext-customization-showcase/
├── client_scripts/
├── server_scripts/
├── doctype_examples/
├── workflows/
├── reports/
├── print_formats/
├── docs/
├── training_guides/
├── screenshots/
└── assets/
```

## Featured examples

### 1. Create Payment Request button

Adds a safe button on approved custom requests to create a standard ERPNext Payment Request with:

- Reference Doctype
- Reference Name
- Party Type
- Party
- Company
- Amount
- Custom remarks

Files:

```text
client_scripts/create_payment_request_button.js
server_scripts/create_payment_request_from_custom_doc.py
```

### 2. Employee Service Request DocType

A clean request-tracking model for HR / employee services.

Files:

```text
doctype_examples/employee_service_request/employee_service_request.json
docs/employee_service_request.md
```

### 3. Iqama Renewal Request workflow

A government-fee request model that can move from Draft to HR Review to GM Approval to Payment Request.

Files:

```text
doctype_examples/iqama_renewal_request/iqama_renewal_request.json
workflows/iqama_renewal_workflow.json
```

### 4. Pending Payment Request report

A query report example to show which approved documents still need payment processing.

Files:

```text
reports/query_reports/pending_payment_requests.sql
reports/query_reports/pending_payment_requests.json
```

### 5. End-user training guide

A simple guide that explains how HR and Accounts users should use the workflow.

Files:

```text
training_guides/end_user_training_payment_workflow.md
```

## Skills demonstrated

- ERPNext customization
- Frappe Framework fundamentals
- Workflow design
- Role-based approval process
- ERPNext client scripting
- ERPNext server scripting
- Query report creation
- Print format customization
- Payment Request process understanding
- HR / Finance process digitization
- End-user training and documentation

## Important privacy note

This repo uses only **dummy data and demo examples**.  
No real company data, employee data, customer data, credentials, or production business logic is included.

## How to use this repo

This is a showcase repository. It is not meant to be installed directly into a production ERPNext site without review.

Use it as:

1. A portfolio sample
2. A reference for ERPNext customization style
3. A starting point for demo customizations
4. A discussion base during interviews

## Author

**Aazad Mir**  
Sr. IT Support Specialist | System & ERP Administrator  
Riyadh, Saudi Arabia

- LinkedIn: https://www.linkedin.com/in/aazadmir1996/
- Portfolio: https://aazad-mir.github.io
