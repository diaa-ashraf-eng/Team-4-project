# Implementation

**Team 4 | DEPI**
Project: AWS Data Protection, Encryption and Privacy Compliance.

Most of the implementation is AWS configuration done in the AWS Console and CloudShell, and it is documented with screenshots in the final report. This folder holds the code and configuration files. Each member names their files with their own name at the start (for example `diaa_scan.py`).

## 1. Files in this folder

| File | Owner | What it does | Report section |
|---|---|---|---|
| `diaa_scan.py` | Diaa | Scans an S3 bucket for sensitive data (replaces Amazon Macie) | 4.3 |
| `diaa_threat_scan.py` | Diaa | Checks CloudTrail events for suspicious activity (replaces GuardDuty) | 4.4 |

Other members add their own files here, for example bucket policies, lifecycle rules, KMS commands, certificate commands and the Lambda function code.

## 2. System requirements

- Python 3.9 or newer.
- The `boto3` library (already installed in AWS CloudShell).
- An AWS IAM user. The root account is not used.
- Region: us-east-1.

## 3. Installation

**In AWS CloudShell (recommended).** Nothing to install.
1. Sign in to the AWS Console with your IAM user and select the Region us-east-1.
2. Open CloudShell.
3. Choose Actions, then Upload file, and upload the script.

**On your own computer.**
1. Install Python 3.9 or newer.
2. Install the library: `pip install boto3`
3. Configure your IAM user credentials: `aws configure`

## 4. Configuration

No code change is needed. The defaults can be changed with options.

| Script | Option | Default | Meaning |
|---|---|---|---|
| `diaa_scan.py` | `--bucket` | `diaa-data-macie` | Bucket to scan |
| `diaa_scan.py` | `--prefix` | empty | Folder inside the bucket |
| `diaa_scan.py` | `--region` | `us-east-1` | AWS Region |
| `diaa_threat_scan.py` | `--days` | `7` | Days of CloudTrail history |
| `diaa_threat_scan.py` | `--max-events` | `5000` | Most recent events to read |
| `diaa_threat_scan.py` | `--region` | `us-east-1` | AWS Region |

## 5. IAM permissions

| Script | Permissions needed |
|---|---|
| `diaa_scan.py` | `s3:ListBucket` and `s3:GetObject` on the bucket |
| `diaa_threat_scan.py` | `cloudtrail:LookupEvents` |

Both scripts only read data. They do not change anything in the account.

## 6. Execution guide

Run the sensitive data scan:

```
python3 diaa_scan.py
python3 diaa_scan.py --bucket diaa-data-macie --prefix synthea/
```

Run the CloudTrail check:

```
python3 diaa_threat_scan.py
python3 diaa_threat_scan.py --days 7 --max-events 5000
```

**What you get.** A table on the screen, a summary, and a CSV report in the current folder (`diaa_findings_report.csv` or `diaa_threat_report.csv`). In the sensitive data report, the examples are masked, so the report does not expose the data.

**Results of our run.**
- `diaa_scan.py`: 7 files scanned, 8 findings (2 High, 3 Medium, 3 Low), 1,689 occurrences.
- `diaa_threat_scan.py`: 5,000 events analyzed, 11 findings (1 High, 2 Medium, 8 Low).

**Common errors.**

| Message | Meaning | What to do |
|---|---|---|
| `NoSuchBucket` | Wrong bucket name | Check `--bucket` |
| `AccessDenied` | The IAM user cannot read the bucket | Ask for the permissions in section 5 |
| Cannot call `cloudtrail:LookupEvents` | The IAM user cannot read CloudTrail | Use the CloudTrail Event history page in the Console |

## 7. API documentation

The API was built by Ahmed Mostafa. It has one endpoint, `GET /hello`, which needs an API key in the header `x-api-key`. A request without a key returns 403, and above the rate limit it returns 429. The full description is in `system-analysis-and-design/deployment-and-integration.md` and in Section 6.1 of the final report.

## 8. Coding standards

- **Names:** files start with the owner's name. Functions and variables have clear names, constants are in capital letters.
- **Comments:** each script starts with a description, its usage and the permissions it needs. Each function has a short description.
- **Modular code:** each script is split into small functions (read, scan, report, save) and a `main` function.
- **Security:** no password or key is written in the code. The scripts use the credentials of the signed-in IAM user. Values in the report are masked.
- **Error handling:** AWS errors are caught and shown with a short message that says what to do.

## 9. Version control

- **Repository:** https://github.com/diaa-ashraf-eng/Team-4-project
- **Branches:** one `main` branch. Each member adds files in their own area and names them with their own name.
- **Commits:** each commit message says what was added, for example `Add sensitive data scan script`.
- **CI/CD:** not used. The resources were created by hand to collect evidence.

## 10. Executable files and deployment

The project does not produce a packaged application (no .exe, .jar or .apk). It is deployed on AWS in one shared account, in the Region us-east-1. The deployed resources are listed in `system-analysis-and-design/deployment-and-integration.md`. The instructor asked us to keep them until the final discussion, and after it each member deletes their resources.
