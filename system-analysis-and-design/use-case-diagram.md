# Use Case Diagram and Descriptions

**Team 4 | DEPI**
The diagram shows the actors and the use cases of the data protection environment. The full description of each use case is in `requirements-gathering/user-stories-and-use-cases.md`.

## 1. Use case diagram

```mermaid
flowchart LR
  owner["Data owner"]
  admin["Cloud administrator"]
  keyadmin["Key administrator"]
  analyst["Security analyst"]
  dev["Developer"]
  auditor["Auditor"]

  subgraph System["AWS Data Protection environment"]
    uc1(["UC-1 Classify data"])
    uc2(["UC-2 Store data in S3 securely"])
    uc3(["UC-3 Manage encryption keys"])
    uc4(["UC-4 Encrypt a data store"])
    uc5(["UC-5 Find sensitive data"])
    uc6(["UC-6 Call the protected API"])
    uc7(["UC-7 Store a secret"])
    uc8(["UC-8 Review compliance and risks"])
  end

  owner --- uc1
  admin --- uc2
  admin --- uc4
  keyadmin --- uc3
  analyst --- uc5
  dev --- uc6
  dev --- uc7
  auditor --- uc8
```

## 2. Actors

| Actor | Description |
|---|---|
| Data owner | Owns the data and decides how sensitive it is |
| Cloud administrator | Builds and secures buckets and data stores in AWS |
| Key administrator | Creates and controls the KMS keys |
| Security analyst | Looks for sensitive data and suspicious activity |
| Developer | Builds applications that use the API and the secrets |
| Auditor | Checks that the controls work |

## 3. Use case descriptions

| ID | Use case | Actor | Main flow | Result |
|---|---|---|---|---|
| UC-1 | Classify data | Data owner | Look at the data, choose one of four levels, apply the handling rules | Data has a level and clear rules |
| UC-2 | Store data in S3 securely | Cloud administrator | Create the bucket with Block Public Access, turn on versioning and encryption, apply the bucket policy | A private, encrypted, versioned bucket |
| UC-3 | Manage encryption keys | Key administrator | Create the key with separate admin and user statements, turn on rotation, review key use | Keys are controlled and audited |
| UC-4 | Encrypt a data store | Cloud administrator | Create the data store, select the customer managed key, check the setting | The data store is encrypted with our key |
| UC-5 | Find sensitive data | Security analyst | Scan the files, read the findings, decide the protection needed | A findings report |
| UC-6 | Call the protected API | Developer | Send an HTTPS request with the API key, API Gateway checks the key and the rate, Lambda answers | 200 with a key, 403 without, 429 above the limit |
| UC-7 | Store a secret | Developer | Create the secret, select the key, let the application read it at run time | No password in code |
| UC-8 | Review compliance and risks | Auditor | Open the control matrix, follow the evidence, read the risk register and limitations | Each control can be verified |
