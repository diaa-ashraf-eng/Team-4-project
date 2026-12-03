# Data Flow and System Behavior

**Team 4 | DEPI**
The diagrams are written in Mermaid, so GitHub shows them directly.

## 1. DFD level 0 (context diagram)

```mermaid
flowchart LR
  owner["Data owner"]
  dev["Developer or API client"]
  aud["Auditor"]
  sys(("AWS Data Protection environment"))

  owner -- "data to protect" --> sys
  sys -- "labelled and protected data" --> owner
  dev -- "API requests over HTTPS" --> sys
  sys -- "API responses" --> dev
  aud -- "evidence requests" --> sys
  sys -- "reports, matrix, logs" --> aud
```

## 2. DFD level 1

```mermaid
flowchart TB
  owner["Data owner"]
  dev["Developer or API client"]
  aud["Auditor"]

  p1(["1. Classify data"])
  p2(["2. Store and encrypt data"])
  p3(["3. Serve the API over TLS"])
  p4(["4. Manage secrets"])
  p5(["5. Monitor and discover"])
  p6(["6. Report compliance"])

  d1[("D1 Data stores: S3, DynamoDB, EBS, RDS, Glacier")]
  d2[("D2 KMS keys")]
  d3[("D3 Logs: CloudTrail and CloudWatch")]
  d4[("D4 Secrets and parameters")]

  owner -- "raw data" --> p1
  p1 -- "labelled data" --> p2
  p2 -- "encrypted data" --> d1
  d2 -- "data keys" --> p2
  dev -- "request with API key" --> p3
  p3 -- "response" --> dev
  p3 -- "access logs" --> d3
  dev -- "secret values" --> p4
  p4 -- "encrypted secrets" --> d4
  d2 -- "key for secrets" --> p4
  d2 -- "key use events" --> d3
  d1 -- "files to scan" --> p5
  d3 -- "events" --> p5
  p5 -- "findings" --> p6
  p6 -- "matrix and risk register" --> aud
```

## 3. Sequence diagram: call the protected API

This flow was tested in Section 6.1 of the report: a request without a key returned 403, with a key it returned 200, and above the rate limit some requests returned 429.

```mermaid
sequenceDiagram
  actor Client
  participant APIGW as API Gateway
  participant Lambda
  participant Logs as CloudWatch Logs

  Client->>APIGW: HTTPS request GET /hello
  APIGW->>APIGW: Check API key and usage plan
  alt No API key
    APIGW-->>Client: 403 Forbidden
  else Rate limit exceeded
    APIGW-->>Client: 429 Too Many Requests
  else Valid key
    APIGW->>Lambda: Invoke function
    Lambda-->>APIGW: statusCode 200
    APIGW-->>Client: 200 OK
  end
  APIGW->>Logs: Access log: source IP, method, path, status
```

## 4. Sequence diagram: save an object in an encrypted bucket

```mermaid
sequenceDiagram
  actor User
  participant S3
  participant KMS
  participant CT as CloudTrail

  User->>S3: Upload object over HTTPS
  S3->>S3: Bucket policy check (HTTP is denied)
  S3->>KMS: Request a data key (depi-s3-key)
  KMS-->>S3: Data key
  S3->>S3: Encrypt object and store it (SSE-KMS)
  S3-->>User: Upload succeeded
  KMS->>CT: Log the key use
```

## 5. Activity diagram: from new data to protected data

```mermaid
flowchart TB
  s0(["Start: new data"]) --> classify["Classify the data into one of four levels"]
  classify --> restricted{"Restricted?"}
  restricted -- "Yes" --> strict["Encrypt with a KMS key, named people only, MFA, log every access"]
  restricted -- "No" --> normal["Apply the handling rules of the level"]
  strict --> store["Store in an encrypted data store"]
  normal --> store
  store --> life["Lifecycle: Standard-IA after 30 days, Glacier after 90 days, expire after 365 days"]
  store --> scan["Scan for sensitive data"]
  scan --> found{"Sensitive data found?"}
  found -- "Yes" --> fix["Review the label, move or protect the data, update the report"]
  found -- "No" --> fin(["End"])
  fix --> fin
  life --> fin
```

## 6. State diagram: life of a KMS key

```mermaid
stateDiagram-v2
  [*] --> Enabled: Create key
  Enabled --> Disabled: Disable key
  Disabled --> Enabled: Enable key
  Enabled --> PendingDeletion: Schedule deletion
  Disabled --> PendingDeletion: Schedule deletion
  PendingDeletion --> Disabled: Cancel deletion
  PendingDeletion --> [*]: Waiting period ends
```

While a key is Enabled, automatic rotation creates new key material every 365 days. The key ID and ARN stay the same.

## 7. Diagrams that do not apply

A class diagram is not used, because the project has no object-oriented code. The project has no application database to model (see the folder README).
