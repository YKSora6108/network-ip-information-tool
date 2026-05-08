# Project Summary

## Selected Project

The selected project is **Option 2: New Code – Create an IPv4/IPv6 Address Application**.

## Project Purpose

The purpose of this application is to help network technicians quickly retrieve public IP and network-related information using a Python application and a REST API.

## Target Users

The target users are:

- Network technicians
- Level 1 support engineers
- IT support staff
- Students learning network automation

## Customer Problem

Network technicians often need to quickly identify public IP information, ISP details, ASN, location, and other network-related information during troubleshooting. Manually checking this information through different websites can be slow and inconsistent.

## Proposed Solution

The proposed solution is a Python-based Network IP Information Tool. The application retrieves public IP information from a REST API, formats the result clearly, and saves reports for future reference.

## Implemented Features

The application includes the following features:

- Retrieve current public IP information
- Display IP version, ISP, ASN, country, region, city, timezone, latitude, and longitude
- Save reports as JSON files
- Save reports as CSV files
- View saved JSON report history
- Handle API/network errors
- Provide automated unit tests
- Run automated tests through GitHub Actions

## Backlog Features Implemented

The team selected the following backlog features for further implementation:

1. CSV report export
2. Saved report history

These features were selected because they improve the usefulness of the tool for technicians. CSV export allows results to be opened in spreadsheet software, while saved report history allows previous lookup results to be reviewed.

## GitHub Workflow

The team used GitHub for version control and collaboration. The workflow included:

- Creating a main branch
- Creating a development branch
- Creating feature branches
- Making commits with clear messages
- Opening pull requests
- Running automated tests through GitHub Actions
- Merging only after tests passed

## Testing Strategy

The project uses automated unit testing with pytest. The tests check:

- IP data formatting
- JSON report creation
- CSV report creation
- Listing saved JSON reports
- Loading saved JSON reports
- API response handling
- API error handling

## CI/CD Pipeline

The project uses GitHub Actions as the CI/CD tool. The workflow automatically runs Python tests when code is pushed or when a pull request is created. This helps prevent broken code from being merged into the main branch.

## Technical Issues and Solutions

One issue encountered was that GitHub Actions could not import local Python modules during automated testing. This was fixed by adding a pytest.ini file and updating the workflow to run tests using `python -m pytest`.

## Team Reflection

The project helped the team practise Python programming, REST API integration, GitHub collaboration, pull requests, automated testing, and CI/CD. The team learned that testing and version control are important for preventing errors when multiple people work on the same codebase.