# Pentest Toolkit — Nmap Scan Analyzer with CVE Correlation

A Python tool that parses Nmap XML output, correlates detected software against a
vulnerability database, and produces an HTML report with a risk dashboard.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![No dependencies](https://img.shields.io/badge/dependencies-none-lightgrey)

---

## Overview

A port scan tells you what is listening. It does not tell you what is exposed.
Turning `21/tcp open ftp` into an actionable finding requires knowing which
software is running, at which version, and whether that combination is affected
by a known vulnerability.

This tool automates that step. It reads an Nmap XML file, extracts each open
service with its product and version, matches it against a vulnerability
database, and renders the result as a prioritised HTML report.

It was built alongside an authorised penetration test on Metasploitable 2, as
the reconnaissance and reporting layer of that exercise.

---

## Why product and version matter

An earlier version of this tool matched vulnerabilities by **service name**.
On the test target, that produced a false positive worth documenting:

| Port | Service | Product | Old verdict | Correct verdict |
|------|---------|---------|-------------|-----------------|
| 21   | ftp     | vsftpd 2.3.4 | CRITICAL — vsftpd backdoor | CRITICAL — correct |
| 2121 | ftp     | ProFTPD 1.3.1 | CRITICAL — vsftpd backdoor | INFO — unaffected |

Both ports run "ftp". Only one runs the backdoored software. Matching on the
service name flagged an unrelated FTP daemon as critically vulnerable.

The same limitation caused a **false negative**: port 1524 was reported as
`ingreslock` and classified as informational, when it is in fact an
unauthenticated root shell.

Correlation is now performed on **product name and version prefix**, which
resolves both cases. False positives erode trust in a scanner; false negatives
are worse.

---

## Features

- **Nmap XML parsing** — extracts hosts, open ports, protocols, services, products and versions
- **Version-aware CVE correlation** — matches on product and version prefix, not service name
- **Wildcard entries** — products vulnerable regardless of version (backdoors) are supported
- **HTML report** — dashboard with host/service counts, severity breakdown and overall risk rating
- **Console output** — findings printed as the analysis runs
- **Zero dependencies** — standard library only

---

## Architecture

```
PentestToolkit/
├── pentest_toolkit.py      # Entry point / orchestration
├── src/
│   ├── parser.py           # Nmap XML -> structured host and port data
│   ├── cve_database.py     # Vulnerability database and matching logic
│   └── report_generator.py # HTML report generation
├── samples/                # Example Nmap XML scans
├── reports/                # Generated reports (git-ignored)
└── templates/
```

The vulnerability database is kept separate from the matching logic and from the
report layer, so entries can be added without touching any other module.

---

## Installation

```bash
git clone https://github.com/eliemehintookou/pentest-toolkit.git
cd pentest-toolkit
```

Python 3.10 or later. No packages required.

## Usage

Produce an Nmap scan with **service and version detection enabled** — the `-sV`
flag is required, since correlation depends on product and version:

```bash
nmap -sV -oX samples/scan_version.xml <target>
```

Then run the analysis:

```bash
python3 pentest_toolkit.py
```

Findings are printed to the console, and an HTML report is written to
`reports/report.html`.

---

## Sample output

Analysis of an authorised scan against Metasploitable 2:

```
[CRITICAL] FTP (21)
   CVE : CVE-2011-2523
   Description : vsftpd 2.3.4 Backdoor Command Execution

[CRITICAL] BINDSHELL (1524)
   CVE : N/A
   Description : Unauthenticated root bind shell (intentional backdoor)

[CRITICAL] IRC (6667)
   CVE : CVE-2010-2075
   Description : UnrealIRCd Backdoor Command Execution

[HIGH] NETBIOS-SSN (139)
   CVE : CVE-2007-2447
   Description : Samba Usermap Script Command Injection

[INFO] ftp (2121)
   No known vulnerability
```

The HTML report presents the same data with a summary dashboard and a
severity-coloured table.

---

## Vulnerability database

Entries are defined in `src/cve_database.py`:

```python
{
    "product": "vsftpd",
    "versions": ["2.3.4"],
    "severity": "CRITICAL",
    "cve": "CVE-2011-2523",
    "title": "vsftpd 2.3.4 Backdoor Command Execution",
}
```

Matching rules:

- the database `product` must appear within the product string reported by Nmap
- an empty `versions` list means every version of that product is affected
- otherwise the detected version must start with one of the listed prefixes,
  so `3.0.20-Debian` matches an entry for `3.0`

Currently covered: vsftpd 2.3.4, Samba 3.x, Apache Tomcat/Coyote 1.1,
UnrealIRCd, and the Metasploitable root bind shell.

---

## Limitations

This is a learning project with a deliberately narrow scope:

- **Small, hand-maintained database** — five entries; absence of a finding means
  "not in this database", never "not vulnerable"
- **No NVD or CVE feed integration** — the database does not update itself
- **Prefix matching only** — no support for version ranges such as
  "affected below 2.4.7"; a vulnerable version outside the listed prefixes is missed
- **No CVSS scoring** — severities are assigned manually per entry
- **Detection quality depends entirely on Nmap** — a service that hides its
  banner yields no product string, and therefore no correlation
- **TCP only, single report format**
- **No exploitation** — the tool identifies potential exposure, it does not confirm it

The last point matters: a version match indicates a *candidate* finding, not a
confirmed vulnerability. Backported security patches are common on Linux
distributions, where a package keeps its upstream version number while the flaw
has already been fixed. Manual verification remains necessary.

## Roadmap

- [ ] Version range comparison instead of prefix matching
- [ ] NVD API lookup to enrich local entries
- [ ] CVSS scores in the report
- [ ] JSON export alongside HTML
- [ ] Flask web interface for uploading a scan and viewing the report
- [ ] Unit tests with `pytest`

---

## Legal notice

This tool is intended for authorised security assessments only. The sample scans
in this repository target Metasploitable 2, a deliberately vulnerable virtual
machine running in an isolated lab. Scanning systems you do not own or have
written permission to test is illegal in most jurisdictions.

## License

MIT

## Author

**Elie MEHINTO** — M1 Cybersecurity & Networks student
[LinkedIn](http://bit.ly/4nk6Yz2) · [GitHub](https://bit.ly/4u5TGJ4)
