
import json
import argparse
from collections import Counter

parser = argparse.ArgumentParser(
    description="AWS Honeypot Log Analyzer"
)
parser.add_argument("logfile", help="Path to honeypot logs")
args = parser.parse_args()

events = []

with open(args.logfile, "r", encoding="utf-8-sig") as file:
    for line in file:
        try:
            event = json.loads(line)

            if isinstance(event, dict) and event.get("ip"):
                events.append(event)

        except json.JSONDecodeError:
            continue

ips = Counter(event["ip"] for event in events)

methods = Counter(
    event["method"] for event in events
    if event.get("method")
)

paths = Counter(
    event["path"] for event in events
    if event.get("path")
)

connections = sum(
    event.get("event") == "connection"
    for event in events
)

empty_methods = sum(
    event.get("method") == ""
    for event in events
)

print("=" * 50)
print("AWS HONEYPOT - SECURITY ANALYSIS")
print("=" * 50)

print(f"Total events: {len(events)}")
print(f"Unique IP addresses: {len(ips)}")
print(f"Connection events: {connections}")
print(f"Empty HTTP methods: {empty_methods}")

print("\nTOP 10 SOURCE IP ADDRESSES")
for ip, count in ips.most_common(10):
    print(f"{ip:<20} {count}")

print("\nHTTP METHODS")
for method, count in methods.most_common():
    print(f"{method:<20} {count}")

print("\nTOP 10 REQUESTED PATHS")
for path, count in paths.most_common(10):
    print(f"{path:<30} {count}")

print("\nAnalysis complete.")
