# Problem Statement and Objectives

**Team 4 | DEPI**

## 1. Problem statement

Organizations keep sensitive data in the cloud: customer records, payment card data and health data. Often this data is not classified, it is stored in buckets and databases with default settings, and nobody can say who used the encryption keys. A public bucket, a stolen credential or a missing certificate can expose the data. This also breaks privacy rules such as GDPR, HIPAA and PCI DSS, which can lead to fines and loss of trust.

Our team needs to show how data can be protected on AWS from the moment it is created until it is destroyed, and how to prove it with evidence.

## 2. Objectives

| # | Objective | How we know it is reached | Report section |
|---|---|---|---|
| 1 | Classify data and define how each class is handled and kept | Four levels with handling rules and a lifecycle rule | 1 |
| 2 | Build a secure S3 baseline | Block Public Access, versioning, encryption, bucket policy, access review | 2 |
| 3 | Control encryption keys | Customer managed keys, separate admins and users, automatic rotation | 3 |
| 4 | Encrypt data stores and find sensitive data | Five data stores encrypted with our keys, a findings report, a DLP plan | 4 |
| 5 | Protect data in transit | TLS enforced, certificate inventory, private connectivity design | 5 |
| 6 | Protect the API and the secrets | API key, throttling, logging, secrets encrypted with our key | 6 |
| 7 | Show compliance and manage risk | Control matrix for GDPR, HIPAA and PCI DSS, and a risk register | 7, 8 |
| 8 | Stay honest about limits | Every unavailable service is listed with its alternative | 9 |

## 3. Related documents

- Scope and deliverables: `planning-and-management/project-proposal.md`
- Requirements: `requirements-gathering/functional-requirements.md` and `requirements-gathering/non-functional-requirements.md`
- Stakeholders and use cases: `requirements-gathering/`
