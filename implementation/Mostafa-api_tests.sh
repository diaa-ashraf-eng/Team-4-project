#!/usr/bin/env bash
# API security tests run in AWS CloudShell (Figures 6.5, 6.6 and 6.7).
# The API key is typed at the prompt and never stored in this file.

URL="https://<API_ID>.execute-api.us-east-1.amazonaws.com/dev/hello"   # replace <API_ID>

# 1) Without an API key -> 403 Forbidden
curl -i "$URL"

# 2) With a valid API key -> 200 OK
read -s -p "API key: " KEY; echo
echo "Key length: ${#KEY}"          # should be 40
curl -i -H "x-api-key: $KEY" "$URL"

# 3) Throttling test: 60 concurrent requests -> 50 x 200 and 10 x 429 (rate 5, burst 10)
seq 1 60 | xargs -P 30 -I{} curl -s -o /dev/null -w "%{http_code}\n" -H "x-api-key: $KEY" "$URL" | sort | uniq -c
