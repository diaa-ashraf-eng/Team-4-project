#!/usr/bin/env python3
"""
diaa_threat_scan.py - Suspicious activity check on CloudTrail (alternative to GuardDuty).

What it does
    Reads the CloudTrail event history (read-only) and flags suspicious activity:
    root user activity, failed console sign-ins, sign-ins without MFA, calls
    refused with AccessDenied, risky changes (CloudTrail, S3 policies, IAM keys,
    KMS keys) and users calling from many IP addresses.
    It is a simple rule-based check. It does not use machine learning or threat
    intelligence like GuardDuty.

Usage (AWS CloudShell, Region us-east-1)
    python3 diaa_threat_scan.py
    python3 diaa_threat_scan.py --days 7 --max-events 5000

Permissions needed: cloudtrail:LookupEvents
Output: a table on screen and the file diaa_threat_report.csv
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone

import boto3
from botocore.exceptions import BotoCoreError, ClientError

DEFAULT_REGION = "us-east-1"
DEFAULT_DAYS = 7
DEFAULT_MAX_EVENTS = 5000
REPORT_FILE = "diaa_threat_report.csv"
MANY_IPS = 4   # a user seen with this many IP addresses is reported

# Event name -> (finding type, severity)
RISKY_EVENTS = {
    "StopLogging": ("DefenseEvasion: CloudTrail logging stopped", "High"),
    "DeleteTrail": ("DefenseEvasion: CloudTrail trail deleted", "High"),
    "UpdateTrail": ("DefenseEvasion: CloudTrail config changed", "Medium"),
    "DeletePublicAccessBlock": ("Policy: S3 Block Public Access removed", "High"),
    "PutBucketPolicy": ("Policy: S3 bucket policy changed", "Medium"),
    "PutBucketAcl": ("Policy: S3 bucket ACL changed", "Medium"),
    "DeleteBucket": ("Impact: S3 bucket deleted", "Medium"),
    "CreateAccessKey": ("Persistence: IAM access key created", "Medium"),
    "CreateUser": ("Persistence: IAM user created", "Low"),
    "AttachUserPolicy": ("PrivilegeEscalation: policy attached to user", "Medium"),
    "PutUserPolicy": ("PrivilegeEscalation: inline policy added", "Medium"),
    "DisableKey": ("Impact: KMS key disabled", "High"),
    "ScheduleKeyDeletion": ("Impact: KMS key deletion scheduled", "High"),
    "DeleteSecret": ("Impact: Secret deleted", "Medium"),
}
DENIED_CODES = ("AccessDenied", "UnauthorizedOperation", "Client.UnauthorizedOperation")
SEVERITY_ORDER = {"High": 0, "Medium": 1, "Low": 2}


class Findings:
    """Collects findings by (type, severity) with a count, users and one example."""

    def __init__(self):
        self._data = defaultdict(lambda: {"count": 0, "users": set(), "example": ""})

    def add(self, finding_type, severity, event, note=""):
        item = self._data[(finding_type, severity)]
        item["count"] += 1
        item["users"].add(user_of(event))
        if not item["example"]:
            item["example"] = f'{event.get("eventName")} @ {event.get("eventTime")} {note}'.strip()

    def add_count_only(self, finding_type, severity):
        self._data[(finding_type, severity)]["count"] += 1

    def rows(self):
        ordered = sorted(self._data.items(), key=lambda x: (SEVERITY_ORDER[x[0][1]], x[0][0]))
        return [{
            "Finding": finding_type,
            "Severity": severity,
            "Count": item["count"],
            "Users": ";".join(sorted(item["users"]))[:60] or "-",
            "Example": item["example"][:80] or "-",
        } for (finding_type, severity), item in ordered]


def user_of(event):
    """Return a readable user name for an event."""
    identity = event.get("userIdentity", {})
    return identity.get("userName") or identity.get("type", "?")


def fetch_events(client, days, max_events):
    """Read CloudTrail events from the last N days, up to max_events."""
    start = datetime.now(timezone.utc) - timedelta(days=days)
    events = []
    for page in client.get_paginator("lookup_events").paginate(StartTime=start):
        for item in page["Events"]:
            events.append(json.loads(item["CloudTrailEvent"]))
            if len(events) >= max_events:
                return events
    return events


def analyze(events):
    """Apply the detection rules to the events and return the findings."""
    findings = Findings()
    ips_per_user = defaultdict(set)

    for event in events:
        identity = event.get("userIdentity", {})
        name = event.get("eventName", "")
        ips_per_user[user_of(event)].add(event.get("sourceIPAddress", "?"))

        if identity.get("type") == "Root":
            findings.add("Policy: Root account usage", "High", event)

        if name == "ConsoleLogin":
            result = (event.get("responseElements") or {}).get("ConsoleLogin")
            mfa = (event.get("additionalEventData") or {}).get("MFAUsed")
            if result == "Failure":
                findings.add("UnauthorizedAccess: Console login failed", "Medium", event)
            elif mfa == "No":
                findings.add("Policy: Console login without MFA", "Low", event)

        if event.get("errorCode") in DENIED_CODES:
            findings.add("Recon: AccessDenied / unauthorized API call", "Low", event,
                         event.get("errorCode", ""))

        if name in RISKY_EVENTS and not event.get("errorCode"):
            finding_type, severity = RISKY_EVENTS[name]
            findings.add(finding_type, severity, event)

    for user, ips in ips_per_user.items():
        if len(ips) >= MANY_IPS:
            findings.add_count_only(
                f"UnauthorizedAccess: user '{user}' used {len(ips)} different IPs", "Low")
    return findings.rows()


def print_report(rows, event_count):
    print(f"{'Severity':9}{'Count':>6}  Finding")
    print("-" * 80)
    for r in rows:
        print(f"{r['Severity']:9}{r['Count']:>6}  {r['Finding']}")
    if not rows:
        print("No suspicious activity detected.")
    by_severity = defaultdict(int)
    for r in rows:
        by_severity[r["Severity"]] += 1
    print("\n=== SUMMARY ===")
    print("Events analyzed :", event_count)
    print("Findings        :", len(rows), dict(by_severity))


def save_report(rows, path):
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved: {path}")


def parse_args():
    parser = argparse.ArgumentParser(description="Check CloudTrail for suspicious activity.")
    parser.add_argument("--region", default=DEFAULT_REGION, help="AWS Region")
    parser.add_argument("--days", type=int, default=DEFAULT_DAYS, help="days of history")
    parser.add_argument("--max-events", type=int, default=DEFAULT_MAX_EVENTS,
                        help="most recent events to read")
    return parser.parse_args()


def main():
    args = parse_args()
    client = boto3.client("cloudtrail", region_name=args.region)
    try:
        events = fetch_events(client, args.days, args.max_events)
    except ClientError as error:
        code = error.response["Error"]["Code"]
        if code == "AccessDeniedException":
            sys.exit("Your IAM user cannot call cloudtrail:LookupEvents. "
                     "Use the CloudTrail Event history page in the Console instead.")
        sys.exit(f"AWS error {code}: {error}")
    except BotoCoreError as error:
        sys.exit(f"Could not reach AWS: {error}")

    print(f"Analyzed {len(events)} CloudTrail events (last {args.days} days, {args.region})\n")
    rows = analyze(events)
    print_report(rows, len(events))
    save_report(rows, REPORT_FILE)


if __name__ == "__main__":
    main()
