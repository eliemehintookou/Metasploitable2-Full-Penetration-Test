# Metasploitable 2 — Full Penetration Test

A complete, authorised penetration test of the Metasploitable 2 virtual machine,
carried out in a supervised lab environment, together with a custom Python tool
built to automate the analysis of the Nmap scans it produced.

The project has two sides that mirror each other: the **offensive** work (finding
and exploiting the vulnerabilities) and a **defensive/analytical** layer (a tool
that reads the scan output and reports what is exposed).

---

## Repository structure

```
Metasploitable2-Full-Penetration-Test/
├── report/         Full engagement report (PDF)
├── screenshots/    Evidence for each phase of the test
│   ├── phase-1/    Reconnaissance
│   ├── phase-2/    Scanning and enumeration
│   ├── phase-3/    Service and web enumeration
│   ├── phase-4/    Vulnerability research
│   └── phase-5/    Exploitation (organised per exploit)
└── toolkit/        Python Nmap-analysis tool (see toolkit/README.md)
```

---

## The engagement

The test followed a five-phase methodology against a single target
(`192.168.41.4`) from a Kali attacker (`192.168.41.3`), both isolated in the lab.

The full write-up is in [`report/pentest-report.pdf`](report/pentest-report.pdf).
Three exploitations were carried out with Metasploit:

- **vsftpd 2.3.4 backdoor** (CVE-2011-2523) over FTP
- **Samba usermap script** (CVE-2007-2447) over SMB, with a Meterpreter reverse shell
- **Tomcat Manager** upload on port 8180 using default credentials

Screenshots documenting each step — from reconnaissance to root — are in
[`screenshots/`](screenshots/), organised by phase.

---

## The toolkit

After the manual test, I wanted to approach the same target from the analyst's
side: given an Nmap scan, what can be flagged automatically?

The result is a Python tool that parses Nmap XML, correlates each detected
service against a vulnerability database using **product and version** (not just
the service name), and produces an HTML report with a risk dashboard.

Building it surfaced a real detection problem worth noting: two ports on the
target run "ftp", but only one runs the backdoored `vsftpd 2.3.4`. Matching by
service name flagged the unrelated `ProFTPD` as critical. Matching by product
and version fixed it. The full explanation is in
[`toolkit/README.md`](toolkit/README.md).

---

## Legal notice

Metasploitable 2 is a deliberately vulnerable machine, published for training and
run here in an isolated lab. Everything in this repository was performed on a
system I was authorised to test. Scanning or attacking systems without explicit
permission is illegal in most jurisdictions.

---

## Author

**Elie MEHINTO** — M1 Cybersecurity & Networks student
[LinkedIn](http://bit.ly/4nk6Yz2) · [GitHub](https://bit.ly/4u5TGJ4)
