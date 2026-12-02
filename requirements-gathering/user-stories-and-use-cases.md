# User Stories and Use Cases

**Team 4 | DEPI**

## 1. User stories

| ID | As a... | I want to... | So that... | Acceptance criteria | Report section |
|---|---|---|---|---|---|
| US-1 | Data owner | Classify data into four levels | Each kind of data gets the right protection | Public, Internal, Confidential and Restricted have a definition, examples and an access rule | 1.2 |
| US-2 | Cloud administrator | Keep S3 buckets private, versioned and encrypted | Data is not exposed or lost by mistake | Block Public Access is on, versioning is on, and default encryption uses a KMS key | 2.1 |
| US-3 | Security officer | Reject requests that do not use HTTPS | Data is not read or written in clear text | A bucket policy denies requests with aws:SecureTransport false. An HTTP upload is denied and an HTTPS upload succeeds | 2.2, 5.3 |
| US-4 | Key administrator | Manage encryption keys that we control | Only approved people can decrypt, and keys are renewed | Customer managed keys exist, administrators and users are separated, and automatic rotation is on | 3.1, 3.2, 3.3 |
| US-5 | Compliance officer | Encrypt every data store with our own keys | Access is controlled and every use of a key is logged | S3, DynamoDB, EBS, RDS and Glacier show our KMS key in their encryption settings | 4.1 |
| US-6 | Security analyst | Find sensitive data in stored files and spot suspicious activity | We know what to protect and notice problems | A findings report lists the data types, severity and counts. A CloudTrail check lists suspicious events | 4.3, 4.4 |
| US-7 | Auditor | See which controls support GDPR, HIPAA and PCI DSS | I can check compliance quickly | The matrix maps each control to the three standards, with evidence and owner | 7 |
| US-8 | Developer | Call the API only with a valid key, and limit the request rate | The API is not abused | A request without a key returns 403. With a key it returns 200. Above the rate limit some requests return 429 | 6.1 |
| US-9 | Developer | Keep passwords and tokens outside the code | A leaked code base does not leak secrets | A secret and a SecureString parameter are encrypted with the key depi-secrets-key | 6.2, 6.3 |
| US-10 | Security officer | Track certificates and enforce TLS | No certificate expires unnoticed and traffic is encrypted | A certificate inventory shows expiry and a renewal plan. TLS is enforced in S3 and API Gateway | 5.1, 5.2, 5.3 |
| US-11 | Team leader | Stay inside the shared budget | The team does not run out of credits | Services billed by the hour are used briefly and deleted. The billing page is checked | 8, 9.2 |

## 2. Use cases

| ID | Use case | Actor | Main flow | Result | Section |
|---|---|---|---|---|---|
| UC-1 | Classify data | Data owner | 1. Look at the data. 2. Choose one of four levels. 3. Apply the handling rules for that level | Data has a level and clear rules | 1.2, 1.3 |
| UC-2 | Store data in S3 securely | Cloud administrator | 1. Create the bucket with Block Public Access. 2. Turn on versioning and default encryption. 3. Apply the bucket policy | A private, encrypted, versioned bucket | 2.1, 2.2 |
| UC-3 | Manage encryption keys | Key administrator | 1. Create the key with separate admin and user statements. 2. Turn on rotation. 3. Review key use in CloudTrail | Keys are controlled and audited | 3 |
| UC-4 | Encrypt a data store | Cloud administrator | 1. Create the data store. 2. Select the customer managed key. 3. Check the encryption setting | The data store is encrypted with our key | 4.1 |
| UC-5 | Find sensitive data | Security analyst | 1. Scan the files in the bucket. 2. Read the findings by type and severity. 3. Decide the protection needed | A findings report | 4.3 |
| UC-6 | Call the protected API | Developer | 1. Send a request over HTTPS with the API key. 2. API Gateway checks the key and the rate. 3. Lambda answers | 200 with a key, 403 without a key, 429 above the limit | 6.1 |
| UC-7 | Store a secret | Developer | 1. Create the secret or parameter. 2. Select the key depi-secrets-key. 3. The application reads it at run time | No password in code | 6.2, 6.3 |
| UC-8 | Review compliance and risks | Auditor | 1. Open the control matrix. 2. Follow the evidence link. 3. Read the risk register and the limitations | The auditor can verify each control | 7, 8, 9 |
