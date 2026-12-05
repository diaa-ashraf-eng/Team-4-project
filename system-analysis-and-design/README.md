# System Analysis and Design

**Team 4 | DEPI**
Project: AWS Data Protection, Encryption and Privacy Compliance.

## Contents

| Item from the guidelines | File |
|---|---|
| Problem statement and objectives | `problem-statement-and-objectives.md` |
| Use case diagram and descriptions | `use-case-diagram.md` |
| Functional and non-functional requirements | `../requirements-gathering/functional-requirements.md` and `../requirements-gathering/non-functional-requirements.md` |
| Software architecture | `software-architecture.md` |
| DFD, sequence, activity and state diagrams | `data-flow-and-system-behavior.md` |
| Technology stack, deployment diagram, component diagram, API documentation, deployment strategy | `deployment-and-integration.md` |

The diagrams are written in Mermaid, so GitHub shows them in the page.

## Items that do not apply

This is a cloud security and infrastructure project. It does not build an application, so some items in the guidelines do not apply.

| Item | Why it does not apply |
|---|---|
| ER diagram, logical and physical schema | We did not design an application database. The DynamoDB table and the RDS instance only show encryption. The sample data is a synthetic patient dataset |
| Class diagram | There is no object-oriented code |
| UI/UX design, wireframes and mockups | There is no user interface. The work is done in the AWS Console and CloudShell |
| CI/CD | The resources were created by hand to collect evidence (see `deployment-and-integration.md`) |

Testing is covered in the folder for testing and reports.
