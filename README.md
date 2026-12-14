# 🛡️ SentinelLog — Automated Log Analysis & Incident Response

## Project Overview

SentinelLog is a Python-based cybersecurity monitoring tool designed to analyze authentication logs, detect suspicious login activities, generate security alerts, and simulate incident response actions.

The project demonstrates practical cybersecurity concepts through a virtualized Ubuntu Server environment.

## Problem Statement

Manually monitoring system authentication logs can be time-consuming and inefficient. Suspicious login activities may remain unnoticed, increasing the risk of unauthorized access.

SentinelLog automates the analysis of authentication logs and identifies suspicious login patterns using rule-based threat detection.

## Key Features

- Authentication log parsing and validation
- Rule-based brute-force detection
- Five-minute detection window
- Source IP identification
- Real-time SSH log monitoring
- JSON-based security alert generation
- Simulated incident response
- Loopback and unspecified IP protection
- Interactive security monitoring dashboard
- Automated unit testing

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Security automation and detection |
| Ubuntu Server | Linux security lab |
| VMware Workstation Pro | Virtualization |
| OpenSSH | Authentication event generation |
| Journalctl | Linux log collection |
| Streamlit | Security dashboard |
| Pandas | Data processing and visualization |
| JSON | Alert storage |
| Unittest | Automated testing |
| Git and GitHub | Version control |

## System Architecture

```mermaid
flowchart TD
    A[SSH Login Activities] --> B[Ubuntu Authentication Logs]
    B --> C[Live Log Monitor]
    C --> D[Log Parser]
    D --> E[Threat Detection Engine]
    E --> F[Incident Response Module]
    F --> G[JSON Security Alerts]
    G --> H[Streamlit Dashboard]
```

## Detection Rule

A security alert is generated when five or more failed authentication attempts are detected from the same source IP address within five minutes.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/SentinelLog.git
cd SentinelLog
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows:

```cmd
.venv\Scripts\activate
```

Activate on Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Project

Analyze sample authentication logs:

```bash
python detector.py
```

Launch the security dashboard:

```bash
python -m streamlit run dashboard.py
```

Run automated tests:

```bash
python -m unittest -v
```

For live monitoring on Ubuntu, configure OpenSSH and appropriate journal-reading permissions, then run:

```bash
python live_monitor.py
```

## Testing Results

- Six automated unit tests passed.
- Sample brute-force patterns were successfully detected.
- Real SSH authentication events were collected and analyzed.
- Security incidents were successfully displayed on the dashboard.
- Loopback IP addresses were identified for review-only responses.

## Security and Ethical Considerations

This project was developed for educational purposes in a controlled virtual lab environment.

Incident response actions are simulated. The application does not perform actual firewall blocking or unauthorized attacks.

## Future Improvements

- Email and notification alerts
- Additional threat detection rules
- Persistent incident storage
- Automatically refreshing dashboards
- Administrator-approved firewall containment
- Improved false-positive reduction

## Learning Outcomes

This project provided practical experience in:

- Python security scripting
- Linux administration
- Networking fundamentals
- Security log analysis
- Threat detection
- Incident response
- Security automation
- Software testing

## Author

BIT Undergraduate  
General Sir John Kotelawala Defence University