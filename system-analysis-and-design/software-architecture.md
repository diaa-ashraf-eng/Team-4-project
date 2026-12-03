# Software Architecture

**Team 4 | DEPI**

## 1. Architecture style

The project is not a classic application, so MVC and microservices do not apply. It uses a **layered, defense-in-depth** design on managed AWS services. Each layer adds a control, so a failure in one layer does not expose the data. The API part is **serverless** (API Gateway and Lambda).

## 2. High-level design

```mermaid
flowchart TB
  subgraph Gov["Governance and identity"]
    IAM["IAM users (no root), Access Analyzer"]
    CLS["Classification and handling standard"]
  end

  subgraph Keys["Key management"]
    KMS["AWS KMS customer managed keys: depi-s3-key, depi-database-key, depi-ebs-key, depi-secrets-key"]
  end

  subgraph Data["Data stores, encrypted at rest"]
    S3["S3 and Glacier"]
    DDB["DynamoDB"]
    EBS["EBS"]
    RDS["RDS PostgreSQL"]
  end

  subgraph App["Application and data in transit"]
    ACM["ACM certificates and TLS"]
    APIGW["API Gateway: API key, usage plan, WAF"]
    LAM["Lambda"]
  end

  subgraph Sec["Secrets"]
    SM["Secrets Manager"]
    PS["Parameter Store"]
  end

  subgraph Mon["Monitoring and discovery"]
    CT["CloudTrail"]
    CW["CloudWatch Logs"]
    SCAN["CloudShell scan scripts"]
  end

  subgraph Comp["Compliance"]
    MAT["Control matrix and risk register"]
  end

  CLS --> S3
  IAM --> S3
  KMS --> S3
  KMS --> DDB
  KMS --> EBS
  KMS --> RDS
  KMS --> SM
  KMS --> PS
  ACM --> APIGW
  APIGW --> LAM
  APIGW --> CW
  KMS -- "key use events" --> CT
  S3 -- "files to scan" --> SCAN
  CT -- "events" --> SCAN
  SCAN --> MAT
```

## 3. Components and their role

| Layer | Components | Role | Report section |
|---|---|---|---|
| Governance and identity | IAM, Access Analyzer, classification standard | Decide who may do what and how each kind of data is handled | 1, 2 |
| Key management | AWS KMS, four customer managed keys | Control encryption and record every use of a key | 3 |
| Data stores | S3, Glacier, DynamoDB, EBS, RDS | Hold the data, encrypted with our keys | 2, 4 |
| Application and transit | API Gateway, Lambda, ACM, WAF | Serve requests over HTTPS with key, rate and firewall checks | 5, 6 |
| Secrets | Secrets Manager, Parameter Store | Keep passwords and tokens out of code, encrypted with depi-secrets-key | 6 |
| Monitoring and discovery | CloudTrail, CloudWatch Logs, scan scripts | Record activity, find sensitive data and suspicious events | 3.4, 4.3, 4.4 |
| Compliance | Control matrix, risk register | Map controls to GDPR, HIPAA and PCI DSS and track risks | 7, 8 |

## 4. Design decisions

- **Customer managed keys, not default keys.** We control who can use a key and every use is logged.
- **One key per data type.** A problem with one key does not affect the other data types.
- **Managed services.** AWS runs the servers, so the team focuses on the controls.
- **Services billed by the hour are used briefly.** This keeps the project inside the 200 USD budget.
- **Alternatives for unavailable services.** Amazon Macie and GuardDuty were not available, so scripts in CloudShell replace them (see Section 4 of the report).
