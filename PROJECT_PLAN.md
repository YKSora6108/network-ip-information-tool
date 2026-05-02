# Project Plan

## Selected Project

**Option 2: New Code – Create an IPv4/IPv6 Address Application**

## Problem

Network technicians often need to quickly check public IP and network information when troubleshooting connectivity, ISP routing, or remote network access problems. Manually searching for this information on different websites can be slow and inconsistent.

## Proposed Solution

Create a Python application that uses a REST API to retrieve public IP and network information, then displays it in a clean and readable format.

## Target Users

- Network technicians
- Level 1 support engineers
- IT students learning network automation
- Helpdesk staff

## Core Requirements

- Retrieve public IP information
- Display ISP and ASN details
- Display country, region, city, and timezone
- Handle API errors
- Save a report to a JSON file
- Include automated tests
- Use GitHub for collaboration
- Use GitHub Actions for CI/CD testing

## MVP Features

| Feature | Description |
|---|---|
| IP lookup | Retrieves public IP information from REST API |
| Formatted output | Displays data clearly in the terminal |
| Error handling | Handles API or network failures |
| JSON report | Saves result to a JSON file |
| Unit tests | Tests main functions |
| GitHub Actions | Runs automated tests on push and pull request |
| CSV export | Saves IP information reports in CSV format |
| Report history | Allows users to view previously saved JSON reports |

## Backlog Features

| Feature | Objective |
|---|---|
| CSV export | Completed - allows technicians to save reports in spreadsheet format |
| Search history | Keep previous lookup records |
| Ping test | Add simple connectivity testing |
| DNS lookup | Add basic DNS troubleshooting |
| Web dashboard | Provide a browser-based user interface |
| Logging | Help troubleshoot application errors |

## Team Roles

| Role | Responsibility |
|---|---|
| Scrum Leader | Manage task progress and communication |
| Developer | Build API and application functions |
| Tester | Write test cases and verify functionality |
| Recorder | Document decisions, progress, and reflection |
| Presenter | Prepare explanation and demo flow |

## Development Strategy

1. Create GitHub repository.
2. Add all members as collaborators.
3. Create `dev` branch.
4. Create feature branches for each task.
5. Each member commits work to their own branch.
6. Open pull requests for review.
7. Merge only after review and passing tests.
8. Use GitHub Actions to run automated tests.
9. Document technical issues and team decisions.

## Suggested Branches

- `main`
- `dev`
- `feature/api-service`
- `feature/formatter`
- `feature/report-writer`
- `feature/tests`
- `feature/github-actions`

## Test Cases

| Test Case | Purpose |
|---|---|
| Valid API response | Check that data is retrieved and parsed |
| Missing fields | Check app does not crash if data is incomplete |
| API failure | Check app displays a clear error |
| Output formatting | Check report includes required fields |
| JSON saving | Check report file is created correctly |
