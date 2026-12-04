# AWS Data Protection, Encryption and Privacy Compliance

**Team 4 | Digital Egypt Pioneers Initiative (DEPI) | December 2026**

This project shows how to protect data on AWS through its whole life: classifying it, storing it securely, encrypting it with keys we control, finding sensitive data, protecting data in transit and the API, and mapping the controls to GDPR, HIPAA and PCI DSS. All data is synthetic. The work was done in one shared AWS account, in the Region us-east-1.

## Team

| Member | Area |
|---|---|
| Mohamed | Data classification and lifecycle |
| Ahmed Adham | S3 secure baseline and access review |
| Seif | KMS keys and key management |
| Diaa (team leader) | Encrypted data stores, sensitive data discovery and DLP |
| Abanob | TLS and certificates |
| Ahmed Mostafa | API security, secrets, compliance matrix and risk register |

## Repository structure

| Folder | Item from the project guidelines | Contents |
|---|---|---|
| `planning-and-management` | Project planning and management | Proposal, project plan, task assignment and roles, risk assessment, KPIs |
| `requirements-gathering` | Requirements gathering | Stakeholder analysis, user stories and use cases, functional and non-functional requirements |
| `system-analysis-and-design` | System analysis and design | Problem statement, use case diagram, architecture, data flow and behavior diagrams, deployment and API documentation |
| `implementation` | Implementation | Source code and configuration files, with a README for installation and execution |
| `final-presentation-testing-reports` | Final presentation, testing and reports | Test plan and test cases, automated tests, bug reports, the final report and the presentation |

## Key results

- **Encrypted data stores:** S3, DynamoDB, EBS, RDS and a Glacier object, all encrypted with customer managed KMS keys.
- **Sensitive data scan:** 7 files scanned, 8 findings, 1,689 occurrences.
- **CloudTrail check:** 5,000 events analyzed, 11 findings, no confirmed attack.
- **Testing:** 29 test cases (28 passed, 1 not run) and 23 automated tests (all passed).
- **Compliance:** 14 controls mapped to GDPR, HIPAA and PCI DSS. This is a mapping, not a certification.

## Limitations

Amazon Macie and GuardDuty were not available in the shared account, so scripts that run in AWS CloudShell replace them. CloudHSM, PrivateLink and VPN were designed but not deployed because of cost. Automatic secret rotation was designed but not enabled. Every limitation is listed with its alternative in the final report and in `final-presentation-testing-reports/bug-reports.md`.

## Where to start

1. Read the final report in `final-presentation-testing-reports`.
2. See the scripts and how to run them in `implementation/README.md`.
3. See the diagrams in `system-analysis-and-design`.
