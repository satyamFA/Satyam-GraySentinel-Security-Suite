import socket
import logging
from scapy.all import IP, TCP, sr1
from datetime import datetime

# Suppress Scapy runtime warnings for cleaner output
logging.getLogger("scapy.runtime").setLevel(logging.ERROR)


def grab_banner(ip, port):
    """Attempt to read the service identification banner."""
    try:
        s = socket.socket()
        s.settimeout(2)
        s.connect((ip, port))
        banner = s.recv(1024).decode(errors='ignore').strip()
        s.close()
        return banner if banner else "Service connected — no banner sent."
    except Exception:
        return "Service active (Protocol hidden or protected)"


def check_vulnerability(banner):
    """Cross-reference banner against known vulnerable version strings."""
    vulnerable_versions = [
        "OpenSSH_7.2", "OpenSSH_6.", "OpenSSH_5.",
        "Apache/2.4.18", "Apache/2.4.6", "Apache/2.2",
        "IIS/7.0", "IIS/6.0",
        "Python/3.6", "Python/3.7",
        "vsftpd 2.3.4",
        "ProFTPD 1.3.3"
    ]
    for version in vulnerable_versions:
        if version in banner:
            return f"⚠️  VULNERABILITY ALERT: Outdated version detected ({version})"
    return "✅ Service appears up-to-date (No known basic matches)."


def scan_port(target, port):
    """Perform a Stealth SYN scan and grab service info if port is open."""
    packet = IP(dst=target) / TCP(dport=port, flags="S")
    response = sr1(packet, timeout=1, verbose=0)

    if response and response.haslayer(TCP) and response.getlayer(TCP).flags == 0x12:
        print(f"\n[🔓] Port {port}: OPEN")

        banner = grab_banner(target, port)
        print(f"    └── Service Info: {banner}")

        vuln_status = check_vulnerability(banner)
        print(f"    └── Security Status: {vuln_status}")

        # Send RST to close the connection stealthily
        sr1(IP(dst=target) / TCP(dport=port, flags="R"), timeout=1, verbose=0)

        return {"port": port, "banner": banner, "status": vuln_status}
    return None


def save_report(target, results):
    """Save scan results to an audit report file."""
    with open("audit_report.txt", "a") as f:
        f.write(f"\n{'='*50}\n")
        f.write(f"GRAYSENTINEL AUDIT REPORT\n")
        f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Target: {target}\n")
        f.write(f"{'='*50}\n")
        for r in results:
            if r:
                f.write(f"[OPEN] Port {r['port']}\n")
                f.write(f"  Banner : {r['banner']}\n")
                f.write(f"  Status : {r['status']}\n\n")


def main():
    print("""
========================================
        GRAYSENTINEL SERVICE AUDITOR
        Built by: SATYAM KUMAR PRINCE
========================================
""")
    target = input("Target IP (e.g., 127.0.0.1): ")

    # Critical SOC audit ports
    ports = [21, 22, 23, 25, 53, 80, 443, 3306, 3389, 8080]

    print(f"[*] Auditing {target} using Stealth SYN methodology...")
    results = []
    for port in ports:
        result = scan_port(target, port)
        if result:
            results.append(result)

    if results:
        save_report(target, results)
        print(f"\n[+] Report saved to audit_report.txt")
    else:
        print("\n[*] No open ports found on scanned range.")

    print("\n✅ Audit Complete.")


if __name__ == "__main__":
    main()
