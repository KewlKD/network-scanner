# Network Asset Scanner

A Python-based network asset reporting tool that processes authorized scan results and generates professional reports in multiple formats.

> **Note:** This project is intended for educational purposes and for use only on systems you own or have explicit authorization to assess.

---

## Features

- Parse scan results
- Generate JSON reports
- Generate CSV reports
- Generate HTML reports
- Clean and modular Python code
- Easy to extend

---

## Project Structure

```
network-asset-scanner/
│
├── main.py
├── scanner.py
├── report.py
├── requirements.txt
├── README.md
│
└── reports/
    ├── scan_report.json
    ├── scan_report.csv
    └── scan_report.html
```

---

## Requirements

- Python 3.10+
- Kali Linux, Ubuntu, Debian, Windows, or macOS

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Run:

```bash
python3 main.py
```

Example output:

```
JSON report: reports/scan_report.json
CSV report: reports/scan_report.csv
HTML report: reports/scan_report.html
```

---

## Example Data,use your ip host

```python
scan_data = [
    {
        "host": "192.168.1.10",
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
```

---

## Output

The project generates three report formats:

- JSON
- CSV
- HTML

Reports are stored inside:

```
reports/
```

---

## Technologies Used

- Python 3
- Kali Linux
- JSON
- CSV
- HTML
- pathlib
- datetime

---

## Future Improvements

- SQLite database
- PDF reports
- Interactive dashboard
- Flask web interface
- Report history
- Logging
- Configuration file
- Unit tests
- Docker support
- GitHub Actions CI/CD

---

## Learning Objectives

This project demonstrates:

- Python programming
- Modular project design
- File handling
- JSON serialization
- CSV generation
- HTML report generation
- Error handling
- Clean code practices

---

## Disclaimer

This repository is intended solely for educational purposes and defensive security workflows. Always obtain permission before assessing or interacting with any network or system that you do not own or administer.

---

## License

MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
