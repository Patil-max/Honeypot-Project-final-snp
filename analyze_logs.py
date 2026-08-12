from collections import Counter

log_file = "honeypot.log"

try:
    with open(log_file, "r") as file:
        logs = file.readlines()
except FileNotFoundError:
    print("No log file found.")
    exit()

ips = []
ports = []

for line in logs:
    parts = line.strip().split("|")

    if len(parts) >= 3:
        ip = parts[1].replace("IP:", "").strip()
        port = parts[2].replace("Port:", "").strip()

        ips.append(ip)
        ports.append(port)

print("\n===================================")
print("       HONEYPOT ATTACK REPORT")
print("===================================")

print(f"Total Connections : {len(logs)}")
print(f"Unique IPs        : {len(set(ips))}")

print("\n--- IP Analysis ---")
for ip, count in Counter(ips).items():
    print(f"{ip} : {count} connection(s)")

print("\n--- Port Analysis ---")
for port, count in Counter(ports).items():
    print(f"{port} : {count} attempt(s)")

print("\nStatus: Suspicious activity detected")
print("===================================")