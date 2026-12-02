# Key Performance Indicators (KPIs)

**Team 4 | DEPI**
This project builds a security setup, not an application. So we do not measure response time, system uptime or user adoption. We measure how well the data is protected, how complete the evidence is, and how well we followed the rules.

| # | KPI | Target | How we measure | Evidence |
|---|---|---|---|---|
| 1 | Data stores encrypted with customer managed KMS keys | All data stores we create (S3, DynamoDB, EBS, RDS, Glacier) | Count the data stores whose encryption setting shows our KMS key | Report Section 4.1 |
| 2 | Buckets with Block Public Access turned on | All project buckets | Check the Permissions tab of each bucket | Report Sections 2.1 and 4.3 |
| 3 | KMS keys with automatic rotation | All four keys | Check the rotation setting of each key | Report Section 3.3 |
| 4 | Sensitive data scan coverage | Every file uploaded to the scan bucket is scanned | Files scanned compared with files uploaded | Report Section 4.3 |
| 5 | Implemented controls mapped to GDPR, HIPAA and PCI DSS | Every implemented control has a mapping | Rows in the compliance control matrix | Report Section 7 |
| 6 | Risks documented with an owner and a mitigation | At least 8 risks, each with an owner | Rows in the risk register | Report Section 8 |
| 7 | Unavailable services documented | Every failed or unavailable service is in a Limitations table with an alternative | Rows in the Limitations tables | Report Section 9.1 |
| 8 | Screenshots that follow the rules | Every screenshot shows the user name, the Region and the resource | Review of the screenshots | All report sections |
| 9 | Budget | Stay within 200 USD. Resources billed by the hour are deleted after use | Billing page after cleanup | Report Section 9.2 |
| 10 | On-time delivery | Each member submits their part with a Limitations table by Day 5 | Parts in the shared document by Day 5 | Project plan |

## Reading the KPIs

- KPIs 1 to 4 show that the data is protected.
- KPIs 5 to 7 show that the work is complete and honest about its limits.
- KPIs 8 to 10 show that the team followed the rules, the budget and the schedule.

The results for each KPI are in the final report, in the sections listed in the Evidence column.
