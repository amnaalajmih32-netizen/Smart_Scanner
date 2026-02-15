import socket

target = input("Enter target IP address: ")

# Port : Service Name
ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP"
}

open_ports = []
report_lines = []

print(f"\nScanning {target}...\n")

for port, service in ports.items():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target, port))

    if result == 0:
        line = f"[OPEN] Port {port} ({service})"
        open_ports.append(port)

        # Security warnings
        if port == 23:
            line += " -> Warning: Telnet is insecure (no encryption)"
        if port == 21:
            line += " -> Warning: FTP may expose credentials"
        if port == 3389:
            line += " -> Warning: RDP exposed - ensure strong authentication"
    else:
        line = f"[CLOSED] Port {port} ({service})"

    print(line)
    report_lines.append(line)
    s.close()

# Summary
summary = f"\nScan finished. Total open ports: {len(open_ports)}"
print(summary)
report_lines.append(summary)

# Save report to file
with open("scan_report.txt", "w") as f:
    for line in report_lines:
        f.write(line + "\n")

print("\nReport saved as scan_report.txt")
