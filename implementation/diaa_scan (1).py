#!/usr/bin/env python3
"""
diaa_scan.py - Sensitive data scan for an S3 bucket (alternative to Amazon Macie).

What it does
    Reads every CSV, TXT and JSON file in an S3 bucket and looks for sensitive
    data with pattern matching. Payment card numbers are also checked with the
    Luhn algorithm and a card-brand prefix. Dates of birth and coordinates are
    found by column name. The examples in the report are masked.

Usage (AWS CloudShell, Region us-east-1)
    python3 diaa_scan.py
    python3 diaa_scan.py --bucket diaa-data-macie --prefix synthea/

Permissions needed: s3:ListBucket and s3:GetObject on the bucket.
Output: a table on screen and the file diaa_findings_report.csv
"""
import argparse
import csv
import io
import re
import sys
from collections import defaultdict

import boto3
from botocore.exceptions import BotoCoreError, ClientError

# ----------------------------------------------------------------------------
# Configuration (defaults can be changed with command-line options)
# ----------------------------------------------------------------------------
DEFAULT_BUCKET = "diaa-data-macie"
DEFAULT_PREFIX = ""
DEFAULT_REGION = "us-east-1"
REPORT_FILE = "diaa_findings_report.csv"
SCANNED_EXTENSIONS = (".csv", ".txt", ".json")

# Card brand prefix and length: Visa, Mastercard, Amex, Discover.
CARD_RX = re.compile(
    r"^(4\d{12}(\d{3})?|5[1-5]\d{14}|2(2[2-9]\d|[3-6]\d\d|7[01]\d|720)\d{12}"
    r"|3[47]\d{13}|6011\d{12}|65\d{14})$"
)

# Columns that identify a field by its name instead of by its content.
DOB_COLUMNS = {"BIRTHDATE", "BIRTH_DATE", "DOB"}
GEO_COLUMNS = {"LAT", "LON", "LATITUDE", "LONGITUDE"}


def luhn_ok(number):
    """Return True if the number is a valid payment card number."""
    digits = "".join(c for c in number if c.isdigit())
    if not CARD_RX.match(digits):          # real card brand prefix and length
        return False
    total = 0
    for position, char in enumerate(reversed(digits)):
        value = int(char)
        if position % 2 == 1:              # double every second digit
            value *= 2
            if value > 9:
                value -= 9
        total += value
    return total % 10 == 0


# name -> (regex, severity, category, validator)
PATTERNS = {
    "SSN": (re.compile(r"\b\d{3}-\d{2}-\d{4}\b"), "High", "Personal info", None),
    "CREDIT_CARD": (
        re.compile(r"(?<![\w\-()])(?<!\d\.)(?:\d[ -]?){12,18}\d(?![\w\-()])(?!\.\d)"),
        "High", "Financial info", luhn_ok,
    ),
    "PASSPORT": (re.compile(r"\bX\d{8}X\b"), "High", "Personal info", None),
    "DRIVERS_LICENSE": (re.compile(r"\bS99\d{6}\b"), "Medium", "Personal info", None),
    "EMAIL": (re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"), "Medium", "Contact info", None),
    "PHONE": (
        re.compile(r"\b(?:\+?1[ -.]?)?\(?\d{3}\)?[ -.]\d{3}[ -.]\d{4}\b"),
        "Medium", "Contact info", None,
    ),
    # Found by column name, so they have no regex.
    "DATE_OF_BIRTH": (None, "Medium", "Personal info", None),
    "COORDINATES": (None, "Low", "Personal info", None),
}


def mask(value):
    """Hide most of a value so the report does not expose the data."""
    value = value.strip()
    if len(value) <= 4:
        return "****"
    return value[:2] + "*" * max(len(value) - 4, 2) + value[-2:]


class Findings:
    """Collects findings and keeps a count, the columns and two masked examples."""

    def __init__(self):
        self._data = defaultdict(lambda: {"count": 0, "columns": set(), "examples": []})

    def add(self, file_key, finding_type, value, column=None):
        item = self._data[(file_key, finding_type)]
        item["count"] += 1
        if column:
            item["columns"].add(column)
        if len(item["examples"]) < 2:
            item["examples"].append(mask(value))

    def rows(self):
        """Return the findings as a list of dictionaries, High severity first."""
        order = {"High": 0, "Medium": 1, "Low": 2}
        rows = []
        for (file_key, finding_type), item in self._data.items():
            _, severity, category, _ = PATTERNS[finding_type]
            rows.append({
                "File": file_key,
                "Type": finding_type,
                "Category": category,
                "Severity": severity,
                "Occurrences": item["count"],
                "Columns": ";".join(sorted(item["columns"])) or "-",
                "Masked_Example": " | ".join(item["examples"]),
            })
        rows.sort(key=lambda r: (order[r["Severity"]], r["File"], r["Type"]))
        return rows


def scan_value(findings, file_key, value, column=None):
    """Apply every regex pattern to one text value."""
    for name, (regex, _, _, validator) in PATTERNS.items():
        if regex is None:
            continue
        for match in regex.findall(value):
            if validator and not validator(match):
                continue
            findings.add(file_key, name, match, column)


def scan_csv(findings, file_key, body):
    """Scan a CSV file cell by cell, using column names for DOB and coordinates."""
    for row in csv.DictReader(io.StringIO(body)):
        for column, value in row.items():
            if not value or not column:
                continue
            name = column.upper()
            if name in DOB_COLUMNS and re.match(r"\d{4}-\d{2}-\d{2}", value):
                findings.add(file_key, "DATE_OF_BIRTH", value, column)
            if name in GEO_COLUMNS:
                findings.add(file_key, "COORDINATES", value, column)
            scan_value(findings, file_key, value, column)


def scan_text(findings, file_key, body):
    """Scan a text file line by line."""
    for line in body.splitlines():
        scan_value(findings, file_key, line)


def list_files(s3, bucket, prefix):
    """Return the keys of the files to scan."""
    keys = []
    for page in s3.get_paginator("list_objects_v2").paginate(Bucket=bucket, Prefix=prefix):
        for obj in page.get("Contents", []):
            if obj["Key"].lower().endswith(SCANNED_EXTENSIONS):
                keys.append(obj["Key"])
    return keys


def read_file(s3, bucket, key):
    """Download one file and return its text."""
    data = s3.get_object(Bucket=bucket, Key=key)["Body"].read()
    return data.decode("utf-8", errors="ignore")


def print_report(rows, files_scanned):
    """Print the findings table and the summary."""
    print(f"{'File':28}{'Type':17}{'Severity':9}{'Count':>7}  Columns")
    print("-" * 90)
    for r in rows:
        print(f"{r['File'][:27]:28}{r['Type']:17}{r['Severity']:9}{r['Occurrences']:>7}  {r['Columns']}")
    by_severity = defaultdict(int)
    for r in rows:
        by_severity[r["Severity"]] += 1
    print("\n=== SUMMARY ===")
    print("Files scanned        :", files_scanned)
    print("Files with findings  :", len({r["File"] for r in rows}))
    print("Total findings       :", len(rows), "(", dict(by_severity), ")")
    print("Total occurrences    :", sum(r["Occurrences"] for r in rows))


def save_report(rows, path):
    """Save the findings to a CSV file."""
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved: {path}")


def parse_args():
    parser = argparse.ArgumentParser(description="Scan an S3 bucket for sensitive data.")
    parser.add_argument("--bucket", default=DEFAULT_BUCKET, help="bucket name")
    parser.add_argument("--prefix", default=DEFAULT_PREFIX, help="folder inside the bucket")
    parser.add_argument("--region", default=DEFAULT_REGION, help="AWS Region")
    return parser.parse_args()


def main():
    args = parse_args()
    s3 = boto3.client("s3", region_name=args.region)
    try:
        keys = list_files(s3, args.bucket, args.prefix)
        print(f"Scanning {len(keys)} files in s3://{args.bucket}/{args.prefix}\n")
        findings = Findings()
        for key in keys:
            body = read_file(s3, args.bucket, key)
            if key.lower().endswith(".csv"):
                scan_csv(findings, key, body)
            else:
                scan_text(findings, key, body)
    except ClientError as error:
        code = error.response["Error"]["Code"]
        hints = {
            "NoSuchBucket": "The bucket name is wrong. Check --bucket.",
            "AccessDenied": "Your IAM user cannot read this bucket (s3:ListBucket, s3:GetObject).",
        }
        sys.exit(f"AWS error {code}: {hints.get(code, error)}")
    except BotoCoreError as error:
        sys.exit(f"Could not reach AWS: {error}")

    rows = findings.rows()
    print_report(rows, len(keys))
    save_report(rows, REPORT_FILE)


if __name__ == "__main__":
    main()
