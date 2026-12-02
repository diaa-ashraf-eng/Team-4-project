# Stakeholder Analysis

**Team 4 | DEPI**
This document lists the people and groups who care about the AWS Data Protection project, what each one needs, and how the project meets that need. The project uses synthetic data, so the stakeholders below are the roles we would serve in a real organization.

## 1. Stakeholders and their needs

| Stakeholder | Role | What they need | Interest | Influence | How the project meets the need |
|---|---|---|---|---|---|
| Data owner (the organization) | Owns the customer, payment and health data | Data is classified, protected and available only to the right people | High | High | Classification scheme and handling standard (Section 1), encrypted data stores (Section 4.1) |
| Security and compliance team | Makes sure the rules are followed | Proof that GDPR, HIPAA and PCI DSS requirements are covered | High | High | Compliance control matrix (Section 7), risk register (Section 8), audit readiness (Section 9.3) |
| Cloud administrators | Run the AWS account | A secure baseline, managed keys, and control of cost | High | High | S3 secure baseline (Section 2), KMS keys and rotation (Section 3), budget rules (Section 9.2) |
| Developers and application owners | Build and run applications that use the data | A protected API, no passwords in code, and encrypted connections | Medium | Medium | API security (Section 6.1), Secrets Manager and Parameter Store (Sections 6.2 and 6.3), TLS (Section 5) |
| Auditors and regulators | Check that controls work | Evidence: screenshots, logs and a clear list of limitations | Medium | High | Evidence in every section, CloudTrail evidence (Section 3.4), consolidated limitations (Section 9.1) |
| Data subjects (patients and customers) | The people the data describes | Privacy of their personal and health data | High | Low | Encryption, access control and sensitive data discovery protect their data (Sections 2, 4 and 5) |
| Project team (six members) | Builds the project | Clear roles, a safe shared account and enough budget | High | High | Task assignment and roles, project plan, and working rules |
| Instructors and DEPI | Evaluate the project | Complete documents on time and honest reporting of limits | High | High | Documents in the project repository, Limitations tables in every section |

## 2. Priority

- **Manage closely** (high interest, high influence): data owner, security and compliance team, cloud administrators, project team, instructors.
- **Keep informed** (medium influence): auditors, developers.
- **Protect** (low influence, high interest): data subjects. Their privacy is the reason for the project.
