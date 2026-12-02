# Risk Assessment and Mitigation Plan

**Team 4 | DEPI**
This plan lists the main risks for data protection on AWS, how likely and how serious each one is, how we reduce it, and who owns it. It matches the risk register in Section 8 of the final report.

## 1. How we rate risks

Likelihood and impact are each rated Low (1), Medium (2) or High (3). The risk score is likelihood times impact.

| Score | Risk level |
|---|---|
| 6 to 9 | High |
| 3 to 4 | Medium |
| 1 to 2 | Low |

## 2. Risk register

| # | Risk | Likelihood | Impact | Score | Level | Mitigation | Owner |
|---|---|---|---|---|---|---|---|
| 1 | S3 bucket accidentally made public | Medium | High | 6 | High | Account-level Block Public Access, Access Analyzer | Ahmed Adham |
| 2 | KMS key policy blocks access or over-grants it | Medium | High | 6 | High | Separate key admins and users, review policies, least privilege | Seif |
| 3 | KMS key deleted or disabled | Low | High | 3 | Medium | Deletion waiting period, CloudTrail alerts on key changes | Seif |
| 4 | Sensitive data stored unclassified or unencrypted | Medium | High | 6 | High | Classification standard, sensitive data discovery, default encryption | Mohamed, Diaa |
| 5 | Excessive permissions (AdministratorAccess for all users) | High | High | 9 | High | Least privilege, MFA, periodic access reviews | Ahmed Adham |
| 6 | Credentials or tokens hardcoded or leaked | Medium | High | 6 | High | Secrets Manager, Parameter Store, KMS encryption, rotation | Ahmed Mostafa |
| 7 | Secrets not rotated (rotation not implemented in this lab) | Medium | Medium | 4 | Medium | 30-day rotation design with a rotation Lambda | Ahmed Mostafa |
| 8 | Expired or mismanaged TLS certificates | Medium | Medium | 4 | Medium | Certificate inventory, ACM renewal, expiry alerts | Abanob |
| 9 | API abuse, brute force or DDoS | Medium | High | 6 | High | API keys, usage plan throttling, WAF rate rules | Ahmed Mostafa |
| 10 | Data exfiltration or undetected breach | Low | High | 3 | Medium | Threat detection, sensitive data discovery, CloudTrail, EventBridge and SNS alerts | Diaa |
| 11 | Unexpected cost exhausts the shared credits | High | Medium | 6 | High | Budget alerts, delete hourly-billed resources after use | Team leader |
| 12 | Data retained longer than necessary | Medium | Medium | 4 | Medium | Lifecycle rules, defined retention periods | Mohamed |

## 3. Notes

- Amazon Macie and GuardDuty were not available on the account plan. For risks 4 and 10 we used scripts that run in CloudShell (a pattern-based scan of the data and an analysis of CloudTrail events). They are simpler than the AWS services and are recorded in the Limitations table.
- Risk 5 is the highest score. The access review in Section 2.5 of the report shows that only the root account has MFA. It recommends MFA for every IAM user and least-privilege policies instead of AdministratorAccess.
- Risk 11 is handled by deleting resources billed by the hour. Following the instructor's request, we delete them after the final discussion.

## 4. Review

The team reviews this plan when the final report is merged. Each owner confirms that the mitigation for their risks is implemented or designed, and notes it in their section.
