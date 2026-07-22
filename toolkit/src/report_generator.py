from datetime import datetime

import os


def generate_html_report(hosts, output_file="reports/report.html"):

    critical = 0
    high = 0
    medium = 0
    info = 0
    total_services = 0

    for host in hosts:
        for port in host["ports"]:

            total_services += 1

            severity = port.get("severity", "INFO")

            if severity == "CRITICAL":
                critical += 1
            elif severity == "HIGH":
                high += 1
            elif severity == "MEDIUM":
                medium += 1
            else:
                info += 1

    if critical > 0:
        overall = "CRITICAL"
    elif high > 0:
        overall = "HIGH"
    elif medium > 0:
        overall = "MEDIUM"
    else:
        overall = "LOW"

    html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Pentest Toolkit Report</title>

<style>

body {{
    font-family: Arial, Helvetica, sans-serif;
    background:#f4f4f4;
    margin:40px;
}}

.container {{
    background:white;
    padding:30px;
    border-radius:10px;
    box-shadow:0 0 10px rgba(0,0,0,.15);
}}

h1 {{
    color:#222;
}}

.summary {{
    display:flex;
    flex-wrap:wrap;
    gap:15px;
    margin-top:20px;
    margin-bottom:30px;
}}

.card {{
    flex:1;
    min-width:150px;
    background:#fafafa;
    border-left:6px solid #3498db;
    padding:15px;
    border-radius:8px;
}}

.card h2 {{
    margin:0;
    font-size:28px;
}}

table {{
    width:100%;
    border-collapse:collapse;
}}

th {{
    background:#222;
    color:white;
    padding:12px;
}}

td {{
    padding:10px;
    border-bottom:1px solid #ddd;
}}

.critical {{
    color:red;
    font-weight:bold;
}}

.high {{
    color:orange;
    font-weight:bold;
}}

.medium {{
    color:blue;
    font-weight:bold;
}}

.info {{
    color:green;
    font-weight:bold;
}}

</style>

</head>

<body>

<div class="container">

<h1>Pentest Toolkit Report</h1>

{datetime.now().strftime('%d/%m/%Y %H:%M:%S')}

<div class="summary">

<div class="card">
<h3>Hosts</h3>
<h2>{len(hosts)}</h2>
</div>

<div class="card">
<h3>Services</h3>
<h2>{total_services}</h2>
</div>

<div class="card">
<h3>Critical</h3>
<h2>{critical}</h2>
</div>

<div class="card">
<h3>High</h3>
<h2>{high}</h2>
</div>

<div class="card">
<h3>Medium</h3>
<h2>{medium}</h2>
</div>

<div class="card">
<h3>Overall Risk</h3>
<h2>{overall}</h2>
</div>

</div>

<table>

<tr>
<th>IP</th>
<th>Port</th>
<th>Service</th>
<th>Severity</th>
<th>CVE</th>
<th>Description</th>
</tr>
"""

    for host in hosts:
            for port in host["ports"]:
                   severity = port.get("severity", "INFO")
                   html += f"""
<tr>
<td>{host['ip']}</td>
<td>{port['port']}/{port['protocol']}</td>
<td>{port['service']} {port['product']} {port['version']}</td>
<td class="{severity.lower()}">{severity}</td>
<td>{port.get('cve', '-')}</td>
<td>{port.get('description', '-')}</td>
</tr>
"""

    html += """
</table>
</div>
</body>
</html>
"""

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html)

    return output_file
