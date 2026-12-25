
import json
import argparse

parser = argparse.ArgumentParser(
    description="Honeypot Log Sanitizer"
)
parser.add_argument("input_file")
parser.add_argument("output_file")
args = parser.parse_args()

ip_mapping = {}
count = 0

safe_paths = {
    "/", "/favicon.ico", "/login",
    "/api/mcp", "/mcp", "/mcp/",
    "/sse", "/test", "/manager/html",
    "/@vite/client"
}

with open(args.input_file, "r", encoding="utf-8-sig") as source:
    with open(args.output_file, "w", encoding="utf-8") as output:

        for line in source:
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue

            if not isinstance(event, dict) or not event.get("ip"):
                continue

            ip = event["ip"]

            if ip not in ip_mapping:
                ip_mapping[ip] = f"SOURCE_{len(ip_mapping) + 1:03d}"

            clean = {
                "ip": ip_mapping[ip]
            }

            if "method" in event:
                method = event["method"]
                clean["method"] = method if method in ("GET", "") else "OTHER"

            if "path" in event:
                path = event["path"]
                clean["path"] = path if path in safe_paths or path == "" else "[REDACTED]"

            if event.get("event") == "connection":
                clean["event"] = "connection"

            output.write(json.dumps(clean) + "\n")
            count += 1

print(f"Sanitized events: {count}")
print(f"Anonymized sources: {len(ip_mapping)}")
print("Sanitization complete.")
