import csv
import json
from pathlib import Path
from datetime import datetime

REPORT_DIR = Path("reports")


def ensure_report_directory():
    """Create reports directory if it doesn't exist."""
    REPORT_DIR.mkdir(exist_ok=True)


def save_json(scan_data, filename="scan_report.json"):
    """
    Save scan results to JSON.
    """
    ensure_report_directory()

    filepath = REPORT_DIR / filename

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(scan_data, file, indent=4)

    return filepath


def save_csv(scan_data, filename="scan_report.csv"):
    """
    Save scan results to CSV.
    """
    ensure_report_directory()

    filepath = REPORT_DIR / filename

    with open(filepath, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Host",
            "Port",
            "Protocol",
            "State",
            "Service"
        ])

        for host in scan_data:
            host_ip = host.get("host", "Unknown")

            for port in host.get("ports", []):
                writer.writerow([
                    host_ip,
                    port.get("port"),
                    port.get("protocol"),
                    port.get("state"),
                    port.get("service")
                ])

    return filepath


def save_html(scan_data, filename="scan_report.html"):
    """
    Generate a simple HTML report.
    """
    ensure_report_directory()

    filepath = REPORT_DIR / filename

    html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Nmap Scan Report</title>
    <style>
        body {{
            font-family: Arial;
            margin: 40px;
            background: #f5f5f5;
        }}

        table {{
            border-collapse: collapse;
            width: 100%;
            background: white;
        }}

        th, td {{
            border: 1px solid #ccc;
            padding: 8px;
            text-align: left;
        }}

        th {{
            background: #333;
            color: white;
        }}

        h1 {{
            color: #333;
        }}
    </style>
</head>
<body>

<h1>Nmap Scan Report</h1>

<p>Generated:
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>

<table>

<tr>
<th>Host</th>
<th>Port</th>
<th>Protocol</th>
<th>State</th>
<th>Service</th>
</tr>
"""

    for host in scan_data:

        host_ip = host.get("host", "Unknown")

        for port in host.get("ports", []):

            html += f"""
<tr>
<td>{host_ip}</td>
<td>{port.get('port')}</td>
<td>{port.get('protocol')}</td>
<td>{port.get('state')}</td>
<td>{port.get('service')}</td>
</tr>
"""

    html += """
</table>

</body>
</html>
"""

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(html)

    return filepath


def generate_reports(scan_data):
    """
    Generate all report formats.
    """
    json_file = save_json(scan_data)
    csv_file = save_csv(scan_data)
    html_file = save_html(scan_data)

    print(f"JSON report: {json_file}")
    print(f"CSV report: {csv_file}")
    print(f"HTML report: {html_file}")