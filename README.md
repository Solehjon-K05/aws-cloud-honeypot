\# AWS Cloud Honeypot \& Threat Intelligence Analysis



!\[AWS](https://img.shields.io/badge/AWS-EC2-FF9900)

!\[Python](https://img.shields.io/badge/Python-3-3776AB)

!\[Linux](https://img.shields.io/badge/Linux-Ubuntu-E95420)

!\[Security](https://img.shields.io/badge/Security-Threat%20Intelligence-red)

!\[Status](https://img.shields.io/badge/Status-Completed-success)



\## Project Overview



Designed and deployed a low-interaction HTTP honeypot

on AWS to observe real-world internet reconnaissance,

automated scanning, and web endpoint discovery.



The honeypot operated for approximately 24 hours,

collecting security telemetry that was subsequently

analyzed using custom Python scripts and open-source

threat intelligence platforms.



\## Objectives



\- Deploy isolated cloud infrastructure.

\- Collect real-world unsolicited internet traffic.

\- Identify automated reconnaissance patterns.

\- Investigate source IP reputation and geolocation.

\- Map observed behaviors to MITRE ATT\&CK.

\- Automate log analysis and evidence sanitization.

\- Safely decommission cloud infrastructure.



\## Architecture



&#x20;   Public Internet

&#x20;          |

&#x20;   Internet Gateway

&#x20;          |

&#x20;   AWS VPC (10.50.0.0/16)

&#x20;          |

&#x20;   Public Subnet

&#x20;          |

&#x20;   AWS Security Group

&#x20;          |

&#x20;   EC2 - Ubuntu Linux

&#x20;          |

&#x20;   Python HTTP Honeypot

&#x20;          |

&#x20;   Systemd / Journald

&#x20;          |

&#x20;   JSON Event Logs

&#x20;          |

&#x20;   Python Analysis \& Sanitization

&#x20;          |

&#x20;   Threat Intelligence Investigation



\## Experiment Results



| Metric | Result |

|---|---:|

| Monitoring duration | 24 hours |

| Total logged events | 82 |

| Unique source IP addresses | 30 |

| HTTP GET requests | 62 |

| Connection-only events | 6 |

| Empty HTTP methods | 14 |

| Most active source events | 22 |

| AWS monthly usage reported | $0.18 |



The reported AWS cost represents account-level

monthly usage at the time of review.



\## Key Security Findings



\### Administrative Endpoint Discovery



Observed requests targeting potential administrative

interfaces and authentication pages:



\- /login

\- /admin/index.html

\- /manager/html

\- /remote/login

\- /cgi-bin/login.cgi



\### API and MCP Discovery



Observed automated probing of potential API and

Model Context Protocol endpoints:



\- /api/mcp

\- /mcp

\- /mcp/

\- /sse



\### Threat Intelligence



The three most active sources were investigated

using IPinfo and AbuseIPDB.



| Source | Location | Events | Abuse Score |

|---|---|---:|---:|

| SOURCE\_018 | United States | 22 | 0% |

| SOURCE\_006 | Netherlands | 8 | 0% |

| SOURCE\_007 | United Kingdom | 7 | 0% |



The sources were associated with known scanning

infrastructure or benign crawler classifications.



The investigation demonstrates why security analysts

must correlate observed behavior with external

threat intelligence rather than automatically

classifying every scanner as malicious.



\## MITRE ATT\&CK



| Technique | ID |

|---|---|

| Active Scanning | T1595 |

| Possible Vulnerability Scanning | T1595.002 |

| Possible Wordlist Scanning | T1595.003 |



These mappings represent observed or suspected

behaviors, not confirmed malicious activity.



\## Technologies Used



\- AWS EC2

\- Amazon VPC

\- AWS Security Groups

\- Ubuntu Linux

\- Python

\- Systemd

\- Journald

\- SSH and SCP

\- Bash

\- PowerShell

\- JSON / JSONL

\- IPinfo

\- AbuseIPDB

\- MITRE ATT\&CK



\## Repository Structure



&#x20;   aws-cloud-honeypot/

&#x20;   ├── src/

&#x20;   │   └── honeypot.py

&#x20;   ├── config/

&#x20;   │   └── honeypot.service

&#x20;   ├── analysis/

&#x20;   │   ├── analyze\_logs.py

&#x20;   │   └── sanitize\_logs.py

&#x20;   ├── logs/

&#x20;   │   └── sanitized-events.jsonl

&#x20;   ├── docs/

&#x20;   │   ├── architecture.md

&#x20;   │   └── investigation-report.md

&#x20;   ├── screenshots/

&#x20;   ├── .gitignore

&#x20;   └── README.md



\## Reproduce the Log Analysis



Python 3 is required.



Run the analysis script against the sanitized dataset:



&#x20;   python analysis/analyze\_logs.py logs/sanitized-events.jsonl



\## Project Evidence



\### 1. Honeypot Monitoring Results



!\[Monitoring Results](screenshots/01-honeypot-monitoring-final-counts.png)



\### 2. Python Security Log Analysis



!\[Log Analysis](screenshots/02-sanitized-log-analysis.png)



\### 3. EC2 Instance Termination



!\[EC2 Cleanup](screenshots/03-ec2-instance-terminated.png)



\### 4. EBS Volume Cleanup



!\[EBS Cleanup](screenshots/04-ebs-volume-cleanup.png)



\### 5. VPC Infrastructure Cleanup



!\[VPC Cleanup](screenshots/05-honeypot-vpc-cleanup.png)



\### 6. AWS Cost and Usage



!\[AWS Costs](screenshots/06-aws-cost-summary.png)

\## Documentation



\- \[Architecture](docs/architecture.md)

\- \[Security Investigation Report](docs/investigation-report.md)

\- \[Sanitized Dataset](logs/sanitized-events.jsonl)



\## Security and Privacy



\- Source IP addresses were pseudonymized.

\- Sensitive log fields were redacted.

\- Raw logs and SSH private keys are excluded.

\- The honeypot was deployed for defensive research.

\- No offensive actions were taken against external systems.

\- Cloud infrastructure was decommissioned after testing.



\## Limitations



The collected events represent observed network

activity, not 82 confirmed cyberattacks.



IP geolocation and reputation do not establish

an individual's identity or malicious intent.



No successful exploitation was identified in the

available logs.



\## Skills Demonstrated



Cloud Security | Security Operations | Threat Intelligence |

Log Analysis | Linux Administration | Python Automation |

Network Security | Evidence Handling | Incident Triage |

AWS Resource Management



\## Author



Solekhdzhon Khuseynov



Computer Systems Technology — Network \& Security



New York City College of Technology (CUNY)



\## Project Status



Completed — December 2026

