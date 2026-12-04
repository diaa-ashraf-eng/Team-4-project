# Test Plan and Test Cases

**Team 4 | DEPI**
Project: AWS Data Protection, Encryption and Privacy Compliance.

## 1. Purpose

This project builds security controls on AWS, not an application. So testing means checking that each control really works: data is encrypted, public access is blocked, plain HTTP is refused, the API rejects requests without a key, and the keys can be used and audited. Each member tested their own area. The evidence is in the final report.

## 2. Scope and approach

| Type of test | What it checks | How |
|---|---|---|
| Manual functional tests | Each AWS control behaves as expected | AWS Console and CloudShell, one IAM user per member, with a screenshot as evidence |
| Automated tests | The two scan scripts (`diaa_scan.py` and `diaa_threat_scan.py`) | Python `unittest` with sample data in memory (section 6) |
| Bug and issue tracking | Problems found and how they were solved | `bug-reports.md` and the Limitations tables of the final report |

**Environment:** one shared AWS account, Region us-east-1, IAM users only (no root), synthetic data only.

**A test passes** when the actual result matches the expected result and the screenshot shows the user name, the Region and the resource.

## 3. Test cases

### Storage and encryption (Diaa, Section 4)

| ID | Scenario | Expected result | Actual result | Status | Evidence |
|---|---|---|---|---|---|
| TC-01 | Upload `test.txt` to `diaa-encrypted-bucket` | The object shows SSE-KMS with the key `depi-s3-key` | The object shows SSE-KMS and the same key | Pass | Figures 4.1, 4.2 |
| TC-02 | Upload `archive-test.txt` with storage class Glacier Flexible Retrieval | The object keeps SSE-KMS with `depi-s3-key` | Storage class Glacier Flexible Retrieval and SSE-KMS with `depi-s3-key` | Pass | Figure 4.8 |
| TC-03 | Create the DynamoDB table `diaa-encrypted-table` with a customer managed key | Encryption shows KMS with `depi-database-key` | Shows KMS and the key ARN | Pass | Figure 4.3 |
| TC-04 | Create the EBS volume `diaa-encrypted-volume` | The volume is encrypted with `depi-ebs-key` | Encrypted, key alias `depi-ebs-key` | Pass | Figures 4.4, 4.5 |
| TC-05 | Create the RDS instance `diaa-encrypted-db` | Encryption is enabled with `depi-database-key` | Encryption Enabled with `depi-database-key` | Pass | Figures 4.6, 4.7 |
| TC-06 | Create the scan bucket `diaa-data-macie` | Block all public access is On | Block all public access is On | Pass | Figure 4.10 |

### S3 baseline and lifecycle (Ahmed Adham, Mohamed, Sections 1 and 2)

| ID | Scenario | Expected result | Actual result | Status | Evidence |
|---|---|---|---|---|---|
| TC-07 | Block Public Access on the baseline bucket | All four options are enabled | All four options enabled | Pass | Figure 2.1 |
| TC-08 | Apply the bucket policy statement DenyInsecureTransport | The policy is saved and denies requests with `aws:SecureTransport` false | Policy saved | Pass | Figure 2.6 |
| TC-09 | Apply the statement DenyUnencryptedObjectUploads | The policy is saved and requires the KMS encryption header on `s3:PutObject` | Policy saved | Pass | Figure 2.7 |
| TC-10 | Create the lifecycle rule `mohamed-data-retention-policy` | The rule is created and enabled (30, 90 and 365 days, old versions after 30 days) | Rule created and enabled. The transitions run after 30 days or more, so they could not be observed during the project | Pass | Figures 1.7, 1.9 |

### Key management (Seif, Section 3)

| ID | Scenario | Expected result | Actual result | Status | Evidence |
|---|---|---|---|---|---|
| TC-11 | `aws kms encrypt` on a 32-byte file with `alias/depi-s3-key` | The output differs from the input | `plaintext.txt` 32 bytes, `ciphertext.txt` 184 bytes, `cmp` reports a difference | Pass | Figure 3.7 |
| TC-12 | `aws kms decrypt` on the ciphertext | The original text is returned | The original text was printed | Pass | Figure 3.8 |
| TC-13 | `aws kms generate-data-key` | A data key is returned (plaintext hidden in the report) | A data key was returned | Pass | Figure 3.8 |
| TC-14 | `aws kms create-grant` then `list-grants` | The grant is created and listed with the same GrantId | The same GrantId appears in both outputs | Pass | Figures 3.9, 3.10 |
| TC-15 | CloudTrail Event history for the lab | Encrypt, Decrypt, GenerateDataKey and CreateGrant appear with the user and no error | All events appear for user Saif with no error code | Pass | Section 3.4.1 |
| TC-16 | Rotation on the four keys | Automatic rotation is enabled with a 365-day period | Enabled on all four keys | Pass | Section 3.3 |

### Data in transit (Abanob, Section 5)

| ID | Scenario | Expected result | Actual result | Status | Evidence |
|---|---|---|---|---|---|
| TC-17 | Upload to `abanob-tls-enforce-7391` over HTTPS | The upload succeeds | The upload succeeded | Pass | Figure 5.3c |
| TC-18 | Upload to the same bucket over HTTP | The request is denied | AccessDenied | Pass | Figure 5.3c |
| TC-19 | Send a plain HTTP request to API Gateway | The request is refused | The request was refused | Pass | Figure 5.3d |
| TC-20 | Connect to RDS with `sslmode=disable` | The connection is rejected | The connection timed out, because the database is inside a VPC and CloudShell is outside it. The value `rds.force_ssl = 1` was read from the Console | Not run | Figure 5.3e, Section 9.1 |

### API and secrets (Ahmed Mostafa, Section 6)

| ID | Scenario | Expected result | Actual result | Status | Evidence |
|---|---|---|---|---|---|
| TC-21 | Test the Lambda function `mostafa-api-lambda` | statusCode 200 | statusCode 200 | Pass | Figure 6.1 |
| TC-22 | `GET /hello` without an API key | 403 Forbidden | 403 Forbidden | Pass | Figure 6.5 |
| TC-23 | `GET /hello` with a valid API key | 200 OK | 200 OK | Pass | Figure 6.6 |
| TC-24 | 60 concurrent requests above the rate limit (rate 5, burst 10) | Some requests are throttled | 50 returned 200 and 10 returned 429 | Pass | Section 6.1 |
| TC-25 | Check the API access log | Events show source IP, method, path and status | CloudWatch log events show these fields | Pass | Figure 6.8 |
| TC-26 | Create a secret and a SecureString parameter with `depi-secrets-key` | Both use the customer managed key | Both created with the key | Pass | Sections 6.2, 6.3 |

### Sensitive data scan and monitoring (Diaa, Section 4)

| ID | Scenario | Expected result | Actual result | Status | Evidence |
|---|---|---|---|---|---|
| TC-27 | Scan `patients.csv` (111 patients) | One SSN and one date of birth per patient. Passport and driver's license only where the cell is not empty | SSN 111, date of birth 111, passport 84, driver's license 90 (the same as the number of non-empty cells) | Pass | Figure 4.11 |
| TC-28 | Read the findings report | Examples are masked | The `Masked_Example` column hides most of each value | Pass | `diaa_findings_report.csv` |
| TC-29 | Run the CloudTrail check on 5,000 events | Known activity is found: bucket policy changes and users without MFA | Found 2 bucket policy changes by AhmedAdham, matching Section 2.2, and 4 sign-ins without MFA, matching Section 2.5 | Pass | Figure 4.13 |

## 4. Results

| Result | Number |
|---|---|
| Test cases | 29 |
| Passed | 28 |
| Failed | 0 |
| Not run | 1 (TC-20) |

No test failed. TC-20 could not run because of the network position of the database, and it is recorded as a limitation.

## 5. What was not tested

- **Automatic secret rotation** (design only): a secret of type Other needs a custom rotation Lambda.
- **Lifecycle transitions** (30, 90 and 365 days): they need more time than the project has.
- **PrivateLink, Site-to-Site VPN and Client VPN:** designs only, because they are billed by the hour.
- **Amazon Macie and GuardDuty:** not available on the account plan. The scripts replace them and are tested in section 6.

## 6. Automated tests

The file `diaa_test_scripts.py` tests the two scan scripts with sample data in memory. It does not call AWS.

| Group | Tests | What it checks |
|---|---|---|
| Card check (Luhn) | 3 | Valid cards pass, a wrong check digit fails, a number without a card brand prefix fails |
| Masking | 2 | Values are hidden in the report |
| Text scan | 5 | SSN, email and card are found, a card before a full stop is found, random numbers and decimals are not cards |
| CSV scan | 5 | Date of birth and coordinates are found by column name, counts match, High comes first, examples are masked |
| CloudTrail analysis | 8 | Root usage, failed sign-in, no MFA, AccessDenied, risky change, many IP addresses, and normal activity gives no finding |

**Run:** `python3 diaa_test_scripts.py`. The test file finds the two scripts in its own folder or in the `implementation` folder next to it.

**Result:** 23 tests ran and 23 passed.
