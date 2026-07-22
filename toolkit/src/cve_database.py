# Base de vulnerabilites indexee par produit et version

VULNERABILITIES = [
    {
        "product": "vsftpd",
        "versions": ["2.3.4"],
        "severity": "CRITICAL",
        "cve": "CVE-2011-2523",
        "title": "vsftpd 2.3.4 Backdoor Command Execution",
    },
    {
        "product": "Samba smbd",
        "versions": ["3.0", "3.X"],
        "severity": "HIGH",
        "cve": "CVE-2007-2447",
        "title": "Samba Usermap Script Command Injection",
    },

{
        "product": "Apache Tomcat/Coyote JSP engine",
        "versions": ["1.1"],
        "severity": "HIGH",
        "cve": "CVE-2020-1938",
        "title": "Apache Tomcat AJP Ghostcat File Read / Inclusion",
    },
    {
        "product": "Metasploitable root shell",
        "versions": [],
        "severity": "CRITICAL",
        "cve": "N/A",
        "title": "Unauthenticated root bind shell (intentional backdoor)",
    },
    {
        "product": "UnrealIRCd",
        "versions": [],
        "severity": "CRITICAL",
        "cve": "CVE-2010-2075",
        "title": "UnrealIRCd Backdoor Command Execution",
    },

]

def find_vulnerability(product, version=""):
    if not product:
        return None

    product = product.lower()
    version = (version or "").lower()

    for entry in VULNERABILITIES:
        if entry["product"].lower() not in product:
            continue

        if not entry["versions"]:
            return entry

        for v in entry["versions"]:
            if version.startswith(v.lower()):
                return entry

    return None
