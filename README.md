# Network Traffic Analyzer

## Overview

A Python-based network traffic analyzer that processes network logs, counts protocol usage, identifies the most active source IP address, and detects suspicious traffic activity.

## Features

* Read and analyze network traffic logs
* Display source IP, destination IP, and protocol
* Count TCP and UDP connections
* Identify the most active source IP
* Detect high connection volume from a source IP
* Generate security alerts for suspicious activity

## Technologies Used

* Python
* Dictionaries
* File Handling

## Log Format

Each log entry follows this format:

```text
Source_IP,Destination_IP,Protocol
```

Example:

```text
192.168.1.10,192.168.1.20,TCP
192.168.1.10,192.168.1.30,UDP
```

## How to Run

```bash
python3 analyzer.py
```

## Example Output

```text
TCP: 4 connections
UDP: 2 connections

Most Active Source IP: 192.168.1.10
Connections: 4

ALERT: High connection volume from 192.168.1.10
Connections: 4
```

## Detection Logic

The analyzer generates an alert when a source IP creates 3 or more connections.

Example:

```text
Connections >= 3
        ↓
Generate Alert
```

## Future Improvements

* Export findings to CSV
* Detect port scanning behavior
* Detect unusual protocols
* Generate HTML reports
* Visualize traffic statistics using charts

## Author

Tanzeel
