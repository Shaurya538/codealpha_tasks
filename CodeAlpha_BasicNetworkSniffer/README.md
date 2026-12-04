# CodeAlpha – Basic Network Sniffer

## Project Overview
This project is a Basic Network Sniffer developed using Python and Scapy as part of the CodeAlpha Cyber Security Internship.

It captures network packets and analyzes their headers to understand network traffic and communication protocols.

## Objectives
- Capture live network packets.
- Identify source and destination IP addresses.
- Analyze network protocols.
- Inspect packet headers and payloads.
- Understand basic network communication.

## Technologies Used
- Python
- Scapy
- Npcap
- Visual Studio Code

## Features
- Live network packet capturing.
- Source and destination IP address detection.
- TCP, UDP and ICMP protocol identification.
- Source and destination port detection.
- Ethernet and IP header analysis.
- TCP, UDP and ICMP header analysis.
- Payload inspection.
- Protocol-based filtering.
- Packet statistics.

## Project Structure

```text
Task-1-Basic-Network-Sniffer/
│
├── network_sniffer.py
├── README.md
└── screenshots
```

## Installation

### 1. Install Python
Download and install Python from the official website.

### 2. Install Npcap
Install Npcap to enable packet capturing on Windows.

### 3. Install Scapy

```bash
pip install scapy
```

## How to Run

1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Run the following command:

```bash
python network_sniffer.py
```

4. Select the desired protocol filtering option.
5. View captured packet information.
6. Press `CTRL + C` to stop capturing and display statistics.

**Note:** Run the terminal as Administrator if required for packet capture permissions.

## Learning Outcomes
- Understanding network packet structures.
- Learning TCP, UDP and ICMP protocols.
- Understanding IP and Ethernet headers.
- Practical experience with packet analysis using Scapy.
- Understanding basic network traffic monitoring.

## Disclaimer
This project is developed for educational purposes and authorized network monitoring only. Capture traffic only on networks where you have permission.

## Internship
**Organization:** CodeAlpha  
**Domain:** Cyber Security  
**Task:** Basic Network Sniffer
