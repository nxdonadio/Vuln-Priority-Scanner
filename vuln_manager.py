import json

# Simulated Scan Data (Similar to what OpenVAS/GVM API returns)
mock_scan_results = [
    {"service": "HTTP", "port": 80, "vuln": "Apache Outdated", "cvss": 7.5, "active": True},
    {"service": "SSH", "port": 22, "vuln": "Weak Cipher", "cvss": 4.0, "active": True},
    {"service": "SMB", "port": 445, "vuln": "EternalBlue Candidate", "cvss": 9.8, "active": False},
    {"service": "FTP", "port": 21, "vuln": "Anonymous Login", "cvss": 5.0, "active": True},
]

def triage_vulnerabilities(results):
    print("--- Vulnerability Triage Report (Priority: High to Low) ---")
    
    # Sorting results by CVSS Score (Descending)
    sorted_vulns = sorted(results, key=lambda x: x['cvss'], reverse=True)

    for v in sorted_vulns:
        # Business logic: Check if the service is actually ACTIVE
        status = "CRITICAL (Service Active)" if v['active'] else "LOW PRIORITY (Service Inactive/Unused)"
        
        print(f"[{v['cvss']}] {v['vuln']} on Port {v['port']} - Status: {status}")

if __name__ == "__main__":
    # In a real environment, you would use 'python-gvm' to fetch live data
    triage_vulnerabilities(mock_scan_results)
