# Ahmed Mostafa - API security and secrets (Section 6)

| File | What it is |
|---|---|
| `lambda_function.py` | Python Lambda `mostafa-api-lambda`, the backend of `mostafa-secure-api` (GET /hello) |
| `api_tests.sh` | CloudShell commands for the 403 / 200 / 429 tests (API key is typed, never stored) |

Everything else in this section was configured in the AWS console (no code): API Gateway API key and usage plan
(rate 5, burst 10, quota 1,000/day), CloudWatch access logging, AWS WAF, Secrets Manager secret
`mostafa/demo-db-credentials` and Parameter Store parameter `/mostafa/demo/api-token`.
No API keys, passwords or secret values are included in this repository.
