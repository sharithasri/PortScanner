import socket

common_ports = {
    20: "FTP Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS"
}

target = input("Enter target IP: ")

print(f"\nScanning Target: {target}")
print("-" * 50)

try:

    target_ip = socket.gethostbyname(target)

    for port in range(20, 101):

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        s.settimeout(2)

        result = s.connect_ex((target_ip, port))

        if result == 0:

            service = common_ports.get(port, "Unknown Service")

            print(f"[OPEN] Port {port} -> {service}")

        s.close()

except socket.gaierror:
    print("Hostname could not be resolved.")

except socket.error:
    print("Could not connect to server.")

print("\nScan Completed.")