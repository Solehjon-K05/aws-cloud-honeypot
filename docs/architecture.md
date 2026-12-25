

\# AWS Honeypot Architecture



\## Infrastructure and Data Flow



```mermaid

flowchart TD

&#x20;   A\[Public Internet]



&#x20;   subgraph AWS\["AWS - us-east-1"]

&#x20;       subgraph VPC\["Honeypot VPC - 10.50.0.0/16"]

&#x20;           B\[Security Group]

&#x20;           C\[EC2 - Ubuntu - t3.micro]

&#x20;           D\[Python HTTP Honeypot]

&#x20;           E\[Systemd and Journald]



&#x20;           B --> C

&#x20;           C --> D

&#x20;           D --> E

&#x20;       end

&#x20;   end



&#x20;   subgraph Local\["Local Windows Workstation"]

&#x20;       F\[Exported Logs]

&#x20;       G\[Python Log Analyzer]

&#x20;       H\[Log Sanitization]

&#x20;       I\[Threat Intelligence Analysis]

&#x20;       J\[Investigation Report]



&#x20;       F --> G

&#x20;       F --> H

&#x20;       G --> I

&#x20;       I --> J

&#x20;   end



&#x20;   A --> B

&#x20;   E -->|SCP Export| F

```



\## Security Controls



\- Dedicated AWS VPC

\- Security group traffic filtering

\- Systemd service management

\- 24-hour automatic runtime limit

\- Local evidence preservation

\- Source IP pseudonymization

\- Sensitive log field redaction

\- Infrastructure cleanup after investigation



\## Technologies



AWS EC2, Amazon VPC, Ubuntu Linux, Python,

Systemd, Journald, SSH, SCP, IPinfo, AbuseIPDB.



