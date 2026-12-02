# Project Proposal: AWS Data Protection

**Team 4 | DEPI**
**Project title:** Data Protection, Encryption and Privacy Compliance on AWS

## 1. Overview

Organizations keep sensitive data in the cloud: customer records, payment card data and health data. If this data is not classified, encrypted and access-controlled, it can be leaked, and the organization can break privacy rules such as GDPR, HIPAA and PCI-DSS.

This project builds a data protection setup on AWS. It follows the data through its life: classifying it, storing it securely, encrypting it at rest and in transit, finding sensitive data, and mapping the controls to compliance requirements.

## 2. Objectives

1. Define a data classification scheme, a data handling standard and a lifecycle policy.
2. Build a secure S3 baseline: Block Public Access, versioning, bucket policies and an access review.
3. Manage encryption keys with AWS KMS: customer managed keys, key policies and automatic rotation.
4. Encrypt data stores (S3, DynamoDB, EBS, RDS, Glacier), find sensitive data, and write a data loss prevention (DLP) plan.
5. Protect data in transit with TLS, certificates and private connectivity design.
6. Secure APIs and secrets, map our controls to GDPR, HIPAA and PCI-DSS, and keep a risk register.

## 3. Scope

**In scope**
- One shared AWS account, one Region (us-east-1), and a 7-day schedule.
- Hands-on work on S3, KMS, DynamoDB, EBS, RDS, Glacier, ACM, API Gateway, Lambda, Secrets Manager and CloudTrail.
- Synthetic data only. No real personal data is used.

**Out of scope or not implemented**
- AWS Private CA and CloudHSM, because of their cost. They are covered as concepts only.
- VPC interface endpoints (PrivateLink), Site-to-Site VPN and Client VPN, because they are billed by the hour. They are covered as designs and concepts.
- Services that the account plan does not allow (for example Amazon Macie and GuardDuty) or that need a domain we do not own (ACM public certificate). Each one is recorded in a Limitations table with the alternative we used.

## 4. Team and areas

| Team member | Area |
|---|---|
| Mohamed | Data classification and lifecycle |
| Ahmed Adham | S3 secure baseline and access review |
| Seif | KMS keys and key policies |
| Diaa | Encrypted data stores, sensitive data discovery and DLP |
| Abanob | TLS and certificates |
| Ahmed Mostafa | API security, secrets, compliance matrix and risk register |

## 5. Deliverables

- Data classification scheme, handling standard and lifecycle policy.
- S3 secure baseline with bucket policy examples and an access review.
- KMS key hierarchy, key policies and lab evidence.
- Encrypted data stores, sensitive data findings report and DLP plan.
- TLS and ACM setup, certificate inventory and data-in-transit architecture.
- API security controls, secrets design, compliance control matrix and risk register.
- One final report that merges all parts, with screenshots as evidence.

## 6. Working rules and constraints

- Everyone uses an IAM user. The root account is not used.
- One Region only: us-east-1.
- Every resource name starts with the owner's name.
- Budget: 200 USD for six people. Services billed by the hour are used briefly and deleted after use.
- Every screenshot shows the user name, the Region and the resource.
- Any service that is not available is recorded in a Limitations table with the error, the cause and the alternative.

## 7. Expected outcome

A working, documented data protection setup on AWS, with evidence for each control, a clear list of limitations, and a mapping of the controls to GDPR, HIPAA and PCI-DSS.
