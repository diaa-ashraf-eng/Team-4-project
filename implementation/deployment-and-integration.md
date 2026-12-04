# Deployment and Integration

**Team 4 | DEPI**

## 1. Technology stack

| Area | Technology |
|---|---|
| Identity | AWS IAM, IAM Access Analyzer |
| Key management | AWS KMS (customer managed keys) |
| Storage and data | Amazon S3, S3 Glacier Flexible Retrieval, Amazon EBS (gp3), Amazon DynamoDB (on-demand), Amazon RDS for PostgreSQL 18 (db.t4g.micro) |
| API | Amazon API Gateway (REST API), AWS Lambda, AWS WAF |
| Certificates | AWS Certificate Manager (ACM) |
| Secrets | AWS Secrets Manager, Systems Manager Parameter Store |
| Monitoring | AWS CloudTrail, Amazon CloudWatch Logs |
| Tools | AWS Console, AWS CloudShell, Python scripts with boto3, draw.io |
| Documents | Shared report, GitHub repository |

There is no frontend and no application database. The DynamoDB table and the RDS instance exist to show encryption with our keys.

## 2. Deployment diagram

```mermaid
flowchart TB
  team["Team members: AWS Console and CloudShell, one IAM user each"]

  subgraph Account["Shared AWS account, Region us-east-1"]
    subgraph S3g["S3 buckets"]
      direction LR
      b1["mohamed-depi-data-retention"]
      b2["adham-secure-baseline"]
      b3["diaa-encrypted-bucket"]
      b4["diaa-data-macie"]
      b5["abanob-tls-enforce-7391"]
    end
    subgraph DBg["Other data stores"]
      direction LR
      ddb["DynamoDB: diaa-encrypted-table"]
      ebs["EBS: diaa-encrypted-volume"]
      rds["RDS: diaa-encrypted-db"]
    end
    subgraph Keyg["Keys and secrets"]
      direction LR
      kms["KMS: four depi keys"]
      sm["Secrets Manager and Parameter Store"]
    end
    subgraph Apig["API and transit"]
      direction LR
      api["API Gateway: mostafa-secure-api"]
      fn["Lambda: mostafa-api-lambda"]
      acm["ACM: imported certificate"]
    end
    subgraph Obsg["Monitoring"]
      direction LR
      ct["CloudTrail"]
      cw["CloudWatch Logs"]
    end
    S3g ~~~ DBg
    DBg ~~~ Keyg
    Keyg ~~~ Apig
    Apig ~~~ Obsg
  end

  team --> Account
```

## 3. Component diagram

```mermaid
flowchart LR
  cls["Classification and handling standard"]
  base["S3 secure baseline"]
  keys["KMS keys"]
  stores["Encrypted data stores"]
  tls["TLS and certificates"]
  api["Protected API"]
  secrets["Secrets and parameters"]
  mon["Monitoring and scan scripts"]
  comp["Compliance matrix and risk register"]

  cls --> base
  base --> keys
  stores --> keys
  secrets --> keys
  tls --> api
  keys --> mon
  stores --> mon
  api --> mon
  mon --> comp
  base --> comp
  api --> comp
  secrets --> comp
```

Each arrow means "depends on" or "sends evidence to".

## 4. API documentation

The API was built by Ahmed Mostafa (Section 6.1 of the report).

| Item | Value |
|---|---|
| API | mostafa-secure-api (REST), stage dev |
| Backend | Lambda function mostafa-api-lambda |
| Endpoint | GET /hello |
| Protocol | HTTPS only, on the default execute-api endpoint |
| Authentication | API key required, sent in the header x-api-key |
| Throttling | Usage plan: rate 5 and burst 10 requests per second, quota 1,000 requests per day |
| Logging | JSON access logs in CloudWatch Logs |

| Request | Response |
|---|---|
| With a valid API key | 200 OK |
| Without an API key | 403 Forbidden |
| Above the rate limit | 429 Too Many Requests |

## 5. Deployment strategy

- **Hosting:** one shared AWS account, one Region (us-east-1), one IAM user per member. The root account is not used.
- **Method:** the resources are created by hand in the AWS Console and CloudShell, because this is a learning project with evidence in screenshots. There is no CI/CD pipeline.
- **Naming:** every resource name starts with the owner's name.
- **Cost control:** services billed by the hour are used briefly. AWS Private CA and CloudHSM are not used.
- **Cleanup:** the instructor asked us to keep the resources until the final discussion. After it, each member deletes their resources and the team checks the billing page.
