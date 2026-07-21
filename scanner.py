import subprocess
import json
import xml.etree.ElementTree as ET

TARGET = input("Enter target (IP or subnet): ")

command = [
    "nmap",
    "-sV",
    "-oX",
    "-",
    TARGET
]

result = subprocess.run(
    command,
    capture_output=True,
    text=True
)

root = ET.fromstring(result.stdout)

hosts = []

for host in root.findall("host"):

    address = host.find("address").attrib["addr"]

    ports = []

    ports_node = host.find("ports")

    if ports_node is not None:

        for port in ports_node.findall("port"):

            state = port.find("state").attrib["state"]

            service = port.find("service")

            ports.append({
                "port": port.attrib["portid"],
                "protocol": port.attrib["protocol"],
                "state": state,
                "service": service.attrib.get("name", "unknown")
            })

    hosts.append({
        "host": address,
        "ports": ports
    })

print(json.dumps(hosts, indent=4))

with open("reports/scan.json", "w") as f:
    json.dump(hosts, f, indent=4)