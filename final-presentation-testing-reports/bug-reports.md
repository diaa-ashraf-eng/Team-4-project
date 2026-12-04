# Bug Reports and Issues

**Team 4 | DEPI**
This file lists the problems found during the project, their cause and how they were solved. The first two are bugs in our own scan script, found by testing. The others are limits of the AWS account. They are also in the Limitations tables of the final report.

## 1. Bugs found in our code

| ID | Issue | How it was found | Cause | Resolution | Status |
|---|---|---|---|---|---|
| BR-04 | The scan reported payment cards that were not cards. Five false findings appeared in `devices.csv` | Running the first version of the scan on the sample files | Some device codes and coordinates are long numbers, and about one in ten numbers passes the Luhn check by chance | A number is now accepted only if it has a real card brand prefix and length (Visa, Mastercard, Amex, Discover), and only if it is not part of a longer number, a code with brackets or a decimal | Fixed. Test: `test_random_long_number_is_not_a_card` and `test_decimal_coordinate_is_not_a_card` |
| BR-05 | A card number at the end of a sentence was missed (`card 4111 1111 1111 1111.`) | Running the scan on the sample text file | The rule that blocks decimal numbers also blocked a full stop after the number | The rule now blocks only a full stop that is followed by a digit | Fixed. Test: `test_card_before_a_full_stop_is_found` |

## 2. Issues caused by the AWS account

| ID | Issue | Cause | Resolution | Report section |
|---|---|---|---|---|
| BR-01 | Amazon Macie redirects to "Complete your account setup" | The shared account is on the AWS Free plan | A Python scan in CloudShell (`diaa_scan.py`) with a findings report | 4.3 |
| BR-02 | Amazon GuardDuty redirects to the same page | The shared account is on the AWS Free plan | A CloudTrail check in CloudShell (`diaa_threat_scan.py`) | 4.4 |
| BR-03 | The class `db.t3.micro` is not offered for RDS | The create form on the Free plan offers only `db.t4g.micro` | Used `db.t4g.micro` (PostgreSQL 18) with the same KMS encryption | 4.6 |
| BR-06 | The test `sslmode=disable` on RDS timed out | The database is inside a VPC and CloudShell is outside it | Read `rds.force_ssl = 1` from the Console, no change made | 5.3 |
| BR-07 | ACM public certificate is not available | No owned domain for DNS validation | A self-signed certificate imported into ACM (testing only) | 5.1 |
| BR-08 | Automatic secret rotation is not enabled | A secret of type Other needs a custom rotation Lambda | A documented design with a 30-day schedule | 6.6 |
| BR-09 | CloudHSM, PrivateLink, Site-to-Site VPN and Client VPN were not deployed | They are billed by the hour and would use too much of the shared credits | Concepts and designs documented | 3.5, 5.4, 5.5 |

## 3. Notes

- The scan scripts find patterns only. They cannot recognize diagnoses or medicines, so health data files show no findings. The classification of those files is based on the type of data, not on the scan (see Section 4.3).
- No security defect was found in the deployed controls: no test case failed (see `test-plan-and-test-cases.md`).
