

\# AWS Cloud Honeypot — Security Investigation Report



\## 1. Executive Summary



A low-interaction Python HTTP honeypot was deployed

on AWS EC2 for a 24-hour observation period to

investigate unsolicited internet traffic, automated

reconnaissance, and web endpoint discovery.



The experiment recorded 82 events from 30 unique

source IP addresses. Observed activity included

automated scanning, administrative endpoint discovery,

and probing of potential API services.



No successful exploitation or compromise was

identified in the collected logs.



\## 2. Experiment Details



\- Observation period: December 24–25, 2026

\- Cloud provider: Amazon Web Services (AWS)

\- Region: us-east-1

\- Instance type: t3.micro

\- Operating system: Ubuntu Linux

\- Honeypot language: Python

\- Logging: Systemd and Journald

\- Duration: Approximately 24 hours

\- Reported AWS monthly usage cost: $0.18

&#x20; (not independently isolated to this experiment)



\## 3. Collected Statistics



| Metric | Count |

|---|---:|

| Total logged events | 82 |

| Unique source IP addresses | 30 |

| HTTP GET requests | 62 |

| Connection-only events | 6 |

| Empty HTTP methods | 14 |

| Most active source events | 22 |



\## 4. Threat Intelligence Investigation



The three most active source IP addresses were

investigated using IPinfo and AbuseIPDB.



| Source | Events | IP Geolocation | Abuse Score |

|---|---:|---|---:|

| SOURCE\_018 | 22 | United States | 0% |

| SOURCE\_006 | 8 | Netherlands | 0% |

| SOURCE\_007 | 7 | United Kingdom | 0% |



SOURCE\_018:

\- Associated with Deepfield Genome scanning.

\- Whitelisted by AbuseIPDB.

\- Historical abuse reports: 2,047.

\- Observed administrative and login endpoint probing.



SOURCE\_006:

\- Associated with Infrawatch Limited.

\- Classified as a benign crawler by AbuseIPDB.

\- Historical abuse reports: 7,779.

\- Observed API and MCP endpoint discovery.



SOURCE\_007:

\- Associated with Infrawatch Limited.

\- Classified as a benign crawler by AbuseIPDB.

\- Historical abuse reports: 4,786.

\- Observed similar API discovery behavior.



IP reputation, hosting ownership, and geolocation

do not establish an attacker's identity or intent.



\## 5. Behavioral Analysis



\### Finding 1: Administrative Endpoint Discovery



Observed requests included:



\- /login

\- /admin/index.html

\- /manager/html

\- /remote/login

\- /cgi-bin/login.cgi



Assessment:

Activity is consistent with automated discovery

of exposed administrative interfaces.



\### Finding 2: API and MCP Endpoint Discovery



Observed requests included:



\- /api/mcp

\- /mcp

\- /mcp/

\- /sse



Assessment:

Activity is consistent with automated discovery

of API services and potential Model Context

Protocol endpoints.



\### Finding 3: Incomplete HTTP Requests



Fourteen events contained empty HTTP methods.



Assessment:

These may represent incomplete requests, connection

probes, unsupported protocols, or scanner activity.

The available logs do not establish the exact cause.



\## 6. MITRE ATT\&CK Mapping



| Technique | ID | Assessment |

|---|---|---|

| Active Scanning | T1595 | Consistent with observed activity |

| Vulnerability Scanning | T1595.002 | Possible, not confirmed |

| Wordlist Scanning | T1595.003 | Possible endpoint enumeration |



These mappings describe observed or suspected

behaviors rather than confirmed malicious intent.



No evidence was collected to confirm successful

exploitation, credential theft, persistence,

or data exfiltration.



\## 7. Security Recommendations



\- Minimize unnecessary public-facing services.

\- Restrict administrative access.

\- Apply least-privilege security group rules.

\- Monitor repeated endpoint discovery attempts.

\- Implement rate limiting where appropriate.

\- Centralize security logs in a SIEM.

\- Correlate IP reputation with observed behavior.

\- Regularly patch internet-facing systems.

\- Remove unused cloud resources.



\## 8. Evidence Handling



Original logs were exported from the EC2 instance

and preserved locally.



Custom Python scripts were developed to analyze

and sanitize the collected data.



Public repository evidence uses pseudonymized

source identifiers and redacted sensitive fields.



Validation confirmed that sanitization preserved

all 82 events and 30 unique source identifiers.



\## 9. Infrastructure Cleanup



\- EC2 instance terminated.

\- EBS volumes checked.

\- Snapshots checked.

\- Dedicated honeypot VPC deleted.

\- Remaining associated resources reviewed.

\- AWS billing and credits reviewed.



\## 10. Limitations



\- Short observation period.

\- Low-interaction HTTP honeypot.

\- Limited application-layer telemetry.

\- IP geolocation does not identify individuals.

\- Reputation scores do not guarantee benign behavior.

\- No full packet capture was analyzed.



\## 11. Conclusion



The experiment demonstrated how publicly exposed

cloud infrastructure receives unsolicited scanning

and reconnaissance traffic.



The project provided practical experience in AWS

infrastructure, Linux administration, Python

automation, security monitoring, threat intelligence,

log analysis, evidence sanitization, and cloud

resource cleanup.



