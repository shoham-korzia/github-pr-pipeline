# GitHub Pull Request ETL Pipeline

## Overview
This project is a simple ETL pipeline built in Python that uses the GitHub REST API to analyse pull requests from the `home-assistant/core` repository.

The pipeline extracts pull request data, transforms it into a cleander structured format, and loads the final results into a CSV file for reporting.

---

## What This Project Does

The system performs the following steps:

### Extract
- Fetches pull requests from the GitHub API
- Retrieves review data for each pull request
- Retrieves status check data for each pull request

### Transform
- Filters only merged pull requests
- Formats and cleans data
- Determines whether code review was approved
- Determines whether all required checks passed
- Reformats timestamps into a readable date format

### Load
- Saves raw extracted data as JSON
- Saves cleaned transformed data as JSON
- Outputs final report as a CSV file

---

## Project Structure
project/
│
├── extract.py
├── transform.py
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
└── output/
├── extract/
├── transform/
└── load/