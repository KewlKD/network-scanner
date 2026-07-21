from report import generate_reports


# Example scan data
scan_data = [
    {
        "host": "192.....", #placeholder for host IP address
        "ports": [
            {
                "port": "22",
                "protocol": "tcp",
                "state": "open",
                "service": "ssh"
            },
            {
                "port": "80",
                "protocol": "tcp",
                "state": "open",
                "service": "http"
            }
        ]
    }
]


if __name__ == "__main__":
    generate_reports(scan_data)