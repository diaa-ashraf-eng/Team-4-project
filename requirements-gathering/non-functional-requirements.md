# Non-functional Requirements

**Team 4 | DEPI**
This list describes how well the project must work: security, compliance, reliability, performance, cost and usability.

| ID | Category | Requirement | How we meet it | Section |
|---|---|---|---|---|
| NFR-1 | Security | Use least privilege and never use the root account | Every member uses an IAM user. The access review recommends MFA and least-privilege policies | 2.5 |
| NFR-2 | Security | Encrypt data at rest with keys we control | S3, DynamoDB, EBS, RDS and Glacier use customer managed KMS keys | 4.1 |
| NFR-3 | Security | Encrypt data in transit | HTTPS only on the API. A bucket policy denies HTTP. Certificates are tracked | 5.3 |
| NFR-4 | Security | No public access to storage | Block Public Access is on at bucket and account level | 2.1 |
| NFR-5 | Compliance | Support GDPR, HIPAA and PCI DSS | Each implemented control is mapped to the three standards | 7 |
| NFR-6 | Auditability | Log key use and API access | CloudTrail records key operations. CloudWatch records API access | 3.4, 6.1 |
| NFR-7 | Reliability | Recover from accidental delete or overwrite | S3 versioning keeps old versions | 2.1 |
| NFR-8 | Performance | Protect the API from overload | Usage plan with rate 5 and burst 10. In a test with 60 concurrent requests, 50 returned 200 and 10 returned 429 | 6.1 |
| NFR-9 | Maintainability | Keep keys, certificates and secrets renewed | Automatic key rotation every 365 days, a certificate renewal plan, and a 30-day secret rotation design | 3.3, 5.2, 6.4 |
| NFR-10 | Cost | Stay within 200 USD for six people | Services billed by the hour are used briefly or not used. AWS Private CA and CloudHSM are not used | 9.2 |
| NFR-11 | Privacy | Use no real personal data | All data in the project is synthetic | 4.3 |
| NFR-12 | Traceability | Know who owns each resource | One Region (us-east-1). Every resource name starts with the owner's name | Project rules |
| NFR-13 | Usability of the documentation | Make the work easy to check | Each step has a short paragraph. Each screenshot shows the user, the Region and the resource. Limitations are listed with the alternative used | All sections |
