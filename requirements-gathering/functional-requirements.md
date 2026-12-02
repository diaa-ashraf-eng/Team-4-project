# Functional Requirements

**Team 4 | DEPI**
This list describes what the project must do. The status shows what was done in the project.

Status values: **Implemented** (built in AWS and shown with evidence), **Documented** (a document or table), **Design only** (explained, not built), **Replaced by alternative** (the AWS service was not available, so we used another way).

| ID | Requirement | Owner | Section | Status |
|---|---|---|---|---|
| FR-1 | Classify data into four levels: Public, Internal, Confidential, Restricted | Mohamed | 1.2 | Documented |
| FR-2 | Define handling rules for each level (encryption, access, retention, deletion, logging) | Mohamed | 1.3 | Documented |
| FR-3 | Apply an S3 lifecycle rule that moves data to cheaper storage and deletes it at the end of retention | Mohamed | 1.4 | Implemented |
| FR-4 | Block public access on the bucket and on the account | Ahmed Adham | 2.1 | Implemented |
| FR-5 | Keep versions of objects to recover from delete or overwrite | Ahmed Adham | 2.1 | Implemented |
| FR-6 | Encrypt bucket data by default with a customer managed key | Ahmed Adham | 2.1 | Implemented |
| FR-7 | Deny bucket requests that do not use HTTPS | Ahmed Adham | 2.2 | Implemented |
| FR-8 | Give controlled access to a bucket through an S3 Access Point | Ahmed Adham | 2.3 | Implemented |
| FR-9 | Find external access with IAM Access Analyzer | Ahmed Adham | 2.4 | Implemented |
| FR-10 | Review IAM users with the credential report | Ahmed Adham | 2.5 | Implemented |
| FR-11 | Create customer managed KMS keys for S3, databases, EBS and secrets | Seif | 3.1 | Implemented |
| FR-12 | Separate key administrators from key users in the key policy | Seif | 3.2 | Implemented |
| FR-13 | Rotate the keys automatically every 365 days | Seif | 3.3 | Implemented |
| FR-14 | Run key operations (encrypt, decrypt, data key, grant) and show them in CloudTrail | Seif | 3.4 | Implemented |
| FR-15 | Encrypt S3, DynamoDB, EBS, RDS and Glacier data with the KMS keys | Diaa | 4.1 | Implemented |
| FR-16 | Find sensitive data in stored files and report the findings | Diaa | 4.3 | Replaced by alternative |
| FR-17 | Detect suspicious activity in the account | Diaa | 4.4 | Replaced by alternative |
| FR-18 | Define a key rotation and audit plan and a data loss prevention plan | Diaa | 4.2, 4.5 | Design only |
| FR-19 | Keep certificates in ACM and a certificate inventory | Abanob | 5.1, 5.2 | Implemented (imported self-signed certificate) |
| FR-20 | Enforce TLS in S3, RDS and API Gateway | Abanob | 5.3 | Implemented for S3 and API Gateway. For RDS the setting was read from the Console |
| FR-21 | Use private connectivity between services and VPN | Abanob | 5.4, 5.5 | Design only |
| FR-22 | Require an API key and reject requests without it | Ahmed Mostafa | 6.1 | Implemented |
| FR-23 | Throttle API requests with a usage plan (rate 5, burst 10, 1,000 requests per day) | Ahmed Mostafa | 6.1 | Implemented |
| FR-24 | Log API access to CloudWatch | Ahmed Mostafa | 6.1 | Implemented |
| FR-25 | Protect the API with a web application firewall | Ahmed Mostafa | 6.1 | Implemented, then removed to avoid hourly charges |
| FR-26 | Store secrets and parameters encrypted with a customer managed key | Ahmed Mostafa | 6.2, 6.3 | Implemented |
| FR-27 | Rotate secrets every 30 days | Ahmed Mostafa | 6.4 | Design only |
| FR-28 | Map the implemented controls to GDPR, HIPAA and PCI DSS | Ahmed Mostafa | 7 | Documented |
| FR-29 | Keep a risk register with owners and mitigations | Ahmed Mostafa | 8 | Documented |
| FR-30 | Record every unavailable service with its alternative | Whole team | 9.1 | Documented |
