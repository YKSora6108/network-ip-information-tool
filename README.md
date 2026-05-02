# Network IP Information Tool

## Project Overview

The **Network IP Information Tool** is a Python application created for network technicians who need a quick way to check public IP and network-related information. The application uses a REST API to retrieve IP details such as public IP address, ISP, ASN, country, region, city, timezone, and approximate coordinates.

This project is suitable for the ITNET205A Network Automation project because it uses Python, REST APIs, GitHub collaboration, automated testing, and CI/CD practices.

## Main Features

- Retrieve public IP information from a REST API
- Display formatted IP/network information
- Handle API or network errors safely
- Save results to a JSON report file
- Provide unit tests for formatting, validation, and file saving
- Run automated tests using GitHub Actions
- Export IP information reports to CSV
- View saved JSON report history

## Project Structure

```text
network-ip-information-tool/
│
├── app.py
├── ip_service.py
├── formatter.py
├── report_writer.py
├── requirements.txt
├── README.md
│
├── tests/
│   ├── test_formatter.py
│   ├── test_report_writer.py
│   └── test_ip_service.py
│
└── .github/
    └── workflows/
        └── python-tests.yml
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/network-ip-information-tool.git
cd network-ip-information-tool
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:

Windows:

```bash
venv\Scripts\activate
```

macOS/Linux:

```bash
source venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run the Application

```bash
python app.py
```

You will see a menu:

```text
1. Get current public IP information
2. View saved report history
3. Exit
```

Choose option `1` to retrieve IP information.

## How to Run Tests

```bash
pytest
```

## CI/CD Pipeline

The project includes a GitHub Actions workflow in:

```text
.github/workflows/python-tests.yml
```

The workflow automatically runs tests when code is pushed or when a pull request is opened against the `main` branch.

## Backlog / Future Enhancements

- Add IPv6-specific API support
- Export reports to CSV
- Add a simple web dashboard
- Add ping and DNS lookup tools
- Add search history
- Add configuration file support
- Add logging for troubleshooting

## Team Workflow

Recommended GitHub workflow:

1. Create a branch for each feature.
2. Commit changes with clear messages.
3. Open a pull request.
4. Ask another team member to review.
5. Merge only when tests pass.

This project uses GitHub branches, pull requests, and automated testing to support collaborative software development.