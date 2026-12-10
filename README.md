# Smart HRM Automation Dashboard

[![HRM Automation CI](https://github.com/Shivakantpandey7370/smart-hrm-automation-platform/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Shivakantpandey7370/smart-hrm-automation-platform/actions/workflows/ci.yml)
A Python-powered web automation dashboard that automates employee management workflows on the OrangeHRM demo platform using Selenium WebDriver and FastAPI.

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-Web_Automation-43B02A?logo=selenium&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D4)
![Output](https://img.shields.io/badge/Output-CSV-217346)

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Running the Application](#running-the-application)
- [API Reference](#api-reference)
- [Automation Workflow](#automation-workflow)
- [Generated Outputs](#generated-outputs)
- [Error Handling](#error-handling)
- [Testing and Quality Checks](#testing-and-quality-checks)
- [Troubleshooting](#troubleshooting)
- [Security and Limitations](#security-and-limitations)
- [Future Enhancements](#future-enhancements)

## Overview

Smart HRM Automation Dashboard combines browser automation, backend API development, and a web interface to streamline repetitive HRM operations.

Users can submit employee details through the dashboard or REST API. The application logs in to OrangeHRM, creates and verifies an employee, extracts employee records across available pages, and exports the results to a CSV file. Execution logs and failure screenshots support troubleshooting.

The project demonstrates modular Python development, REST API integration, input validation, browser lifecycle management, pagination, exception handling, and automated reporting.

## Key Features

| Feature | Description |
| --- | --- |
| Automated login | Authenticates with supplied OrangeHRM credentials. |
| Employee creation | Navigates to the PIM module and submits employee details. |
| Employee verification | Searches for the newly created employee by ID. |
| Paginated extraction | Collects employee records from available pages. |
| CSV reporting | Exports employee data to a structured CSV file. |
| Interactive dashboard | Provides a browser-based interface for running automation and viewing results. |
| REST API | Exposes automation through a FastAPI endpoint. |
| Swagger UI | Supports interactive API testing. |
| Input validation | Validates submitted request fields. |
| Execution logging | Records automation progress and errors. |
| Failure screenshots | Captures screenshots when errors occur and the browser is available. |
| Browser cleanup | Closes the browser after execution, including failure scenarios. |
| Setup scripts | Provides PowerShell scripts for local setup and application startup. |

## Technology Stack

| Category | Technologies |
| --- | --- |
| Programming language | Python |
| Backend | FastAPI, Uvicorn |
| Web automation | Selenium WebDriver, Google Chrome, ChromeDriver |
| Validation | Pydantic |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Template engine | Jinja2 |
| Form processing | Python Multipart |
| Reporting | CSV |
| Diagnostics | Python logging, browser screenshots |
| Setup and execution | PowerShell |
| Version control and CI configuration | Git, GitHub, GitHub Actions |

The project was developed and tested on Windows using Python 3.14.0. Dependency versions are defined in `requirements.txt`. Chrome and ChromeDriver versions may change with browser updates.

## System Architecture

```mermaid
flowchart TD
    U[User] --> D[Web Dashboard]
    U --> S[Swagger UI / API Client]
    D --> A[FastAPI API Layer]
    S --> A
    A --> V[Pydantic Validation]
    V --> B[Automation Service]
    B --> W[Selenium WebDriver]
    W --> H[OrangeHRM Demo]
    H --> W
    W --> B
    B --> C[CSV Output]
    B --> L[Execution Logs]
    B --> F[Failure Screenshots]
    B --> A
    A --> R[Automation Result]
```

The dashboard and API provide access to the automation service, while Selenium handles interaction with the external OrangeHRM website. Supporting utilities manage file generation and logging.

## Project Structure

```text
smart-hrm-automation-platform/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   ├── automation/
│   │   ├── __init__.py
│   │   ├── browser.py
│   │   └── orangehrm.py
│   ├── routers/
│   │   ├── __init__.py
│   │   └── automation.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── automation_service.py
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── csv_handler.py
│   │   └── logger.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── script.js
├── requirements.txt
├── setup.ps1
├── run.ps1
├── .gitignore
└── README.md
```

Local runtime directories such as `.venv/`, `drivers/`, `output/`, `logs/`, and `screenshots/` are excluded from version control. They may be created during setup or execution.

## Getting Started

### Prerequisites

- Windows with PowerShell
- Python 3.14.0 (tested version)
- Google Chrome installed
- Internet access to OrangeHRM and dependency/driver download services
- Git, if cloning the repository

### Option 1 — Recommended: PowerShell setup

Run the following commands in PowerShell from the project root directory.

### Configure PowerShell for the current session

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

### Unblock trusted downloaded scripts

Review the scripts before running them.

```powershell
Unblock-File -Path .\setup.ps1, .\run.ps1
```

### Automatic project setup

```powershell
.\setup.ps1 -DownloadChromeDriver
```
### Automatic Python Detection

The setup script automatically detects an available Python
installation using either the `python` command or the `py`
launcher.

If the `python` command is unavailable or affected by a
Windows PATH or Microsoft Store alias issue, the script
automatically falls back to `py`.

- Automatic Python executable detection
- Python launcher fallback
- No manual PATH modification required when either command works
- Clear error message if Python is unavailable

The Python launcher fallback was successfully tested on
Windows with Python 3.14.0.







The setup script automatically creates the virtual environment,
installs dependencies, downloads a compatible ChromeDriver,
creates required directories, and validates Python syntax.

### Start the application

```powershell
.\run.ps1
```

Open the application:

- Dashboard: http://127.0.0.1:8000/
- Swagger API: http://127.0.0.1:8000/docs

Fresh ZIP installation successfully tested on Windows
with Python 3.14.0 on December 9, 2026.

The execution policy change applies only to the current
PowerShell session. Managed devices may enforce additional restrictions.


### Option 2 — Manual installation

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```powershell
python -m pip install -r requirements.txt
```

Check the installation:

```powershell
python -m pip check
python -m compileall -q app
```

If browser initialization requires a local ChromeDriver, obtain a compatible version from the official [Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/) page and place it at:

```text
drivers/chromedriver.exe
```

Browser initialization is implemented in `app/automation/browser.py`.

## Running the Application

### Recommended startup

```powershell
.\run.ps1
```

### Manual startup

With the virtual environment activated, run:

```powershell
python -m uvicorn app.main:app --reload
```

| Interface | Local URL |
| --- | --- |
| Automation dashboard | http://127.0.0.1:8000/ |
| Swagger API documentation | http://127.0.0.1:8000/docs |

The URLs are available while the local FastAPI server is running. This is a local application, not a hosted public demo.

### Using the dashboard

1. Open the dashboard in your browser.
2. Enter the OrangeHRM username and password.
3. Enter the employee's first name, last name, and an unused employee ID.
4. Click **Run Automation**.
5. Review the execution result and generated CSV file.

Use only authorized demo credentials and synthetic employee information.

### Terminal-based automation

With the virtual environment activated:

```powershell
python -m app.automation.orangehrm
```

Enter the requested credentials and employee details when prompted.

To stop the FastAPI server, press `Ctrl+C` in the server terminal.

## API Reference

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/` | Render the automation dashboard. |
| POST | `/api/automation/run` | Execute the employee automation workflow. |
| GET | `/docs` | Open interactive Swagger documentation. |

### Request fields

The automation accepts the following inputs. Use Swagger UI for the exact request schema and validation rules.

| Field | Purpose |
| --- | --- |
| Username | OrangeHRM login username |
| Password | OrangeHRM login password |
| First name | Employee first name |
| Last name | Employee last name |
| Employee ID | An employee identifier not already in use |

### Example successful response

The following response shape is based on a successful local Swagger test. Employee names and IDs are illustrative; the record count varies with the demo database.

```json
{
  "success": true,
  "message": "Automation completed successfully",
  "inserted_employee": {
    "employee_id": "34565",
    "first_name": "Demo",
    "last_name": "Employee"
  },
  "total_employees": 84,
  "csv_file": "output/employees.csv",
  "failed_step": null
}
```

Check the `success`, `message`, and `failed_step` fields to determine the reported execution outcome.

## Automation Workflow

```mermaid
flowchart TD
    A[Receive and validate inputs] --> B[Initialize Chrome WebDriver]
    B --> C[Open OrangeHRM and log in]
    C --> D[Navigate to PIM]
    D --> E[Create employee]
    E --> F[Verify employee by ID]
    F --> G[Reset search filters]
    G --> H[Extract paginated employee records]
    H --> I[Generate CSV]
    I --> J[Log out and close browser]
    J --> K[Return execution result]
```

On failure, the application records the error, attempts to capture a screenshot if the browser is available, and performs browser cleanup.

## Generated Outputs

| Output | Local path | Purpose |
| --- | --- | --- |
| Employee report | `output/employees.csv` | Extracted employee records |
| Execution log | `logs/automation.log` | Automation progress and diagnostics |
| Failure screenshots | `screenshots/` | Visual evidence for debugging failures |

### CSV schema

```text
employee_id,first_name,last_name,job_title,employment_status,sub_unit,supervisor
```

The CSV report can be opened in Microsoft Excel, Google Sheets, or other CSV-compatible software. It is a CSV export, not a native `.xlsx` workbook.

### Execution logs

Logs include browser initialization, login status, employee creation and verification, extraction progress, CSV generation, errors, and cleanup information.

Generated outputs are kept local and are not committed to GitHub by default.

## Error Handling

The application includes handling for:

- Missing or invalid input fields
- Invalid login credentials
- Employee creation and verification failures
- Selenium timeout exceptions
- WebDriver initialization and execution errors
- Unexpected exceptions

Browser cleanup is performed using a `finally` block. Screenshots are captured on failure when a browser session is available.

## Testing and Quality Checks

## Testing and Quality Checks

### Local and Fresh Installation Testing

| Test | Status |
|---|---|
| Fresh GitHub ZIP download | ✅ Passed |
| Automatic virtual environment creation | ✅ Passed |
| Automatic dependency installation | ✅ Passed |
| Python dependency verification | ✅ Passed |
| Automatic ChromeDriver download | ✅ Passed |
| Python syntax validation | ✅ Passed |
| PowerShell setup script | ✅ Passed |
| PowerShell startup script | ✅ Passed |
| FastAPI server startup | ✅ Passed |
| Dashboard loading | ✅ Passed |
| Swagger API loading | ✅ Passed |
| Employee creation | ✅ Passed |
| Employee verification | ✅ Passed |
| Multi-page employee extraction | ✅ Passed |
| CSV file generation | ✅ Passed |
| Execution logging | ✅ Passed |
| Login failure handling | ✅ Passed |
| Failure screenshot capture | ✅ Passed |
| Improved logout functionality | ✅ Passed |
| Automatic browser cleanup | ✅ Passed |
| Logout retry recovery | Not separately tested |

### Latest Live Testing Results

| Parameter | Result |
|---|---|
| Testing date | December 9, 2026 |
| Operating system | Windows |
| Python version | 3.14.0 |
| Fresh ZIP installation | Successful |
| Fresh ZIP employee extraction | 133 records |
| Pagination | 3 pages |
| Post-improvement employee extraction | 115 records |
| Improved logout | Successful on first attempt |
| CSV generation | Successful |
| Browser cleanup | Successful |

### Logout Reliability Improvements

- Multiple fallback locators
- Maximum three retry attempts
- Dropdown visibility verification
- Stale element exception handling
- Click interception handling
- Login page confirmation
- Detailed retry logging

The improved logout function was successfully verified
during live end-to-end automation testing.

### Continuous Integration (CI)

The project uses GitHub Actions for automated quality checks.

- Python environment setup
- Dependency installation and validation
- Python syntax verification
- Configured automated checks

Workflow configuration:

`.github/workflows/ci.yml`

Earlier CI executions passed successfully.
The latest workflow status is available in the Actions tab.

### External Website Dependency

OrangeHRM is a shared public demo website.
Employee counts, website availability, response times,
and test data may change between executions.


### Useful verification commands

```powershell
python -m pip check
python -m compileall -q app
Get-ChildItem .\output
Get-ChildItem .\logs
```

When a local ChromeDriver is installed:

```powershell
.\drivers\chromedriver.exe --version
```

## Troubleshooting

| Problem | Suggested action |
| --- | --- |
| Python command not recognized | Confirm Python is installed and accessible from PowerShell. |
| Missing Python dependencies | Activate `.venv` and install `requirements.txt`. |
| Script execution blocked | Review the script and check the current PowerShell execution policy. |
| ChromeDriver version mismatch | Update the driver to match the installed Chrome version. |
| ChromeDriver blocked by Windows | Review Windows security notifications and organizational policies; use a trusted official driver. |
| Dashboard unavailable | Confirm the server is running and port 8000 is available. |
| OrangeHRM login timeout | Check network connectivity, site availability, and logs. |
| Duplicate employee ID | Use an unused employee ID. |
| CSV unavailable | Review the automation response and execution logs. |
| Automation failure | Inspect local logs and failure screenshots. |

## Security and Limitations

- Do not commit credentials, access tokens, virtual environments, browser binaries, generated employee data, logs, or failure screenshots.
- The application is intended for authorized testing against the OrangeHRM demo platform using synthetic employee information.
- The OrangeHRM demo is an external shared service. Maintenance, network failures, UI changes, and other users' activity can affect automation results.
- Employee records and their total count may change between executions.
- The application is designed for local development and testing. Public deployment would require additional authentication, authorization, secret management, and operational safeguards.

## Future Enhancements

Potential improvements, not currently claimed as implemented:

- Native Excel (`.xlsx`) export
- Historical execution reports and analytics
- Database-backed persistence
- Background job processing
- Expanded automated test coverage
- Containerized deployment

## Official Resources

- [OrangeHRM Demo](https://opensource-demo.orangehrmlive.com/)
- [Python Documentation](https://docs.python.org/3/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [Chrome for Testing](https://googlechromelabs.github.io/chrome-for-testing/)

## Developer

**GitHub:** [Shivakantpandey7370](https://github.com/Shivakantpandey7370)

**Repository:** [smart-hrm-automation-platform](https://github.com/Shivakantpandey7370/smart-hrm-automation-platform)

---

Built to demonstrate practical Python backend development, browser automation, REST API integration, and reliable data extraction.
