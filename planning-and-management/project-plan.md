# Project Plan: AWS Data Protection

**Team 4 | DEPI**
The project runs in 7 working days. Each team member owns one area.

## 1. Timeline (Gantt chart)

■ = the task is planned on that day.

| Owner | Task | D1 | D2 | D3 | D4 | D5 | D6 | D7 |
|---|---|---|---|---|---|---|---|---|
| Mohamed | Data lifecycle map and classification scheme | ■ | ■ | | | | | |
| Mohamed | Handling standard and lifecycle policy | | | ■ | | | | |
| Mohamed | Apply one lifecycle rule in S3 and write the part | | | | ■ | | | |
| Ahmed Adham | Secure bucket: Block Public Access, versioning, SSE-S3 | ■ | | | | | | |
| Ahmed Adham | Bucket policies and S3 Access Point | | ■ | | | | | |
| Ahmed Adham | Access Analyzer and access review | | | ■ | | | | |
| Ahmed Adham | Switch to the KMS key and write the part | | | ■ | ■ | | | |
| Seif | Create KMS keys and send the ARNs | ■ | | | | | | |
| Seif | Key rotation, key hierarchy, key policy design | | ■ | | | | | |
| Seif | KMS lab in CloudShell and CloudTrail evidence | | | ■ | | | | |
| Seif | CloudHSM concepts and write the part | | | | ■ | | | |
| Diaa | Macie bucket, discovery job, GuardDuty | ■ | ■ | | | | | |
| Diaa | Encrypted data stores (S3, DynamoDB, EBS, RDS, Glacier) | | ■ | ■ | | | | |
| Diaa | Rotation and audit plan, findings report, DLP plan, write the part | | | | ■ | | | |
| Abanob | ACM certificate and certificate inventory | ■ | ■ | | | | | |
| Abanob | TLS enforcement and VPC endpoints design | | | ■ | | | | |
| Abanob | VPN concepts, architecture diagram, write the part | | | | ■ | | | |
| Ahmed Mostafa | API Gateway and Lambda security controls | ■ | ■ | | | | | |
| Ahmed Mostafa | Secrets Manager and Parameter Store | | | ■ | | | | |
| Ahmed Mostafa | Report template, compliance matrix and risk register (empty) | | | | ■ | | | |
| Ahmed Mostafa | Compliance matrix, risk register, merge and review the report | | | | | ■ | ■ | |
| Whole team | 10-minute check that nobody is blocked | | | ■ | | | | |
| Whole team | Submit each part with its Limitations table | | | | | ■ | | |
| Whole team | Review own part | | | | | | ■ | |
| Whole team | Cleanup of resources and rehearsal (50 seconds each) | | | | | | | ■ |

## 2. Milestones

| Day | Milestone |
|---|---|
| 1 | Everyone logs in. Seif sends the KMS key ARNs in the first two hours. Mohamed sends the classification draft to Ahmed Adham. |
| 2 | Implementation work. Diaa runs the sensitive data discovery. Ahmed Adham finishes the S3 baseline. |
| 3 | Everyone uses the KMS keys. 10-minute meeting to check that nobody is blocked. |
| 4 | All implementation and screenshots are finished. |
| 5 | Each member submits their part in the shared document, with a Limitations table. |
| 6 | Ahmed Mostafa merges and reviews the report. Each member reviews their own part. |
| 7 | Cleanup of resources and presentation rehearsal. |

## 3. Dependencies

- Seif sends the KMS keys on Day 1, because Ahmed Adham, Diaa and Ahmed Mostafa use them.
- Mohamed sends the classification to Ahmed Adham on Day 1. It decides the bucket levels.
- Abanob and Ahmed Adham agree on the TLS bucket policy.
- Diaa and Abanob agree on the RDS instance. One instance is enough for both.

## 4. Deliverables

| Owner | Deliverable |
|---|---|
| Mohamed | Data classification scheme, data handling standard, lifecycle policy |
| Ahmed Adham | S3 secure baseline, bucket policy examples, access review |
| Seif | KMS key hierarchy, key policy design, KMS lab evidence |
| Diaa | Encrypted data stores, key rotation and audit plan, sensitive data findings report, DLP plan |
| Abanob | TLS and ACM setup, certificate inventory, data-in-transit architecture |
| Ahmed Mostafa | Secrets rotation design, API security controls, compliance control matrix, risk register |
| Whole team | One final report that merges all parts, with a consolidated Limitations table |

## 5. Resource allocation

**People:** six team members, one area each (see the Gantt chart).

**Budget:** 200 USD for the whole team. Services billed by the hour (RDS, EC2, NAT Gateway) are used briefly. AWS Private CA (about 400 USD per month) and CloudHSM are not used.

**Environment:** one shared AWS account, one Region (us-east-1), IAM users only (no root). Every resource name starts with the owner's name.

**Tools:** AWS Console, AWS CloudShell, draw.io, and a shared document template.

## 6. Notes

- Amazon Macie and GuardDuty were not available on the account plan. We replaced them with scripts that run in CloudShell.
- Services that were too costly or needed a domain we do not own (Private CA, CloudHSM, VPN, PrivateLink, ACM public certificate) were documented as designs or replaced by an alternative.
- Every case is recorded in the Limitations tables of the final report.
- Following the instructor's request, cleanup of the AWS resources is done after the final discussion.
