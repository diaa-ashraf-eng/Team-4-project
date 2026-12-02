# Task Assignment and Roles

**Team 4 | DEPI**
Each team member owns one area of the project and one section of the final report.

## 1. Roles

| Team member | Role | Area | Report section |
|---|---|---|---|
| Mohamed | Speaker 1 | Data lifecycle, classification and lifecycle policy | Section 1 |
| Ahmed Adham | Speaker 2 | S3 secure baseline and access review | Section 2 |
| Seif | Speaker 3 | KMS keys and key management | Section 3 |
| Diaa | Speaker 4 and team leader | Encrypted data stores, sensitive data discovery and DLP | Section 4 |
| Abanob | Speaker 5 | TLS, certificates and data in transit | Section 5 |
| Ahmed Mostafa | Speaker 6 and report integrator | API security, secrets, compliance matrix and risk register | Sections 6, 7 and 8 |

## 2. Responsibilities

| Team member | Main tasks |
|---|---|
| Mohamed | Draw the data lifecycle map. Define the four classification levels. Write the data handling standard and the lifecycle policy. Apply one lifecycle rule in S3. |
| Ahmed Adham | Create the secure baseline bucket (Block Public Access, versioning, encryption). Write and test bucket policies. Create an S3 Access Point. Run IAM Access Analyzer. Review IAM access with the credential report. |
| Seif | Create the KMS keys and send the ARNs to the team on Day 1. Design the key policies. Turn on automatic rotation. Draw the key hierarchy. Run the KMS lab and show the CloudTrail evidence. Write the CloudHSM concepts. |
| Diaa | Encrypt S3, DynamoDB, EBS, RDS and Glacier with the KMS keys. Scan the sample data for sensitive data and write the findings report. Check CloudTrail for suspicious activity. Write the key rotation and audit plan and the DLP plan. |
| Abanob | Request or import the certificates in ACM and keep the certificate inventory. Show TLS enforcement in S3, RDS and API Gateway. Explain VPC endpoints. Write the VPN concepts. Draw the data-in-transit architecture. |
| Ahmed Mostafa | Build and secure the API (Lambda, API Gateway, authentication, throttling, logging). Create the secret and the parameter. Compare Secrets Manager and Parameter Store. Build the compliance control matrix and the risk register. Merge and review the final report. |

## 3. Team leader tasks

- Coordinate the team and run the short check on Day 3 to see that nobody is blocked.
- Keep the project repository on GitHub and upload the documents.
- Watch the shared budget (200 USD) and make sure resources billed by the hour are deleted.
- Agree with the instructor on what is submitted and when.

## 4. Dependencies between members

- Seif sends the KMS keys on Day 1. Ahmed Adham, Diaa and Ahmed Mostafa use them.
- Mohamed sends the classification to Ahmed Adham on Day 1. It decides the bucket levels.
- Abanob and Ahmed Adham agree on the TLS bucket policy.
- Diaa and Abanob use one RDS instance for both parts.

## 5. Working agreement

- Everyone uses an IAM user. The root account is not used.
- One Region only: us-east-1.
- Every resource name starts with the owner's name.
- Every screenshot shows the user name, the Region and the resource. No password, key or secret value is shown.
- Anything unavailable or failed goes into the Limitations table of the owner's section: service, error, cause and alternative.
- Each member submits their part with a Limitations table by Day 5.
