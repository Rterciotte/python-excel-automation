🇧🇷 Portuguese version: [README_PTBR.md](README_PTBR.md)

# Python Excel Automation

Business-oriented automation tool for consolidating, cleaning, formatting and analyzing Excel spreadsheets using Python.

This project demonstrates how repetitive reporting workflows can be automated through data processing pipelines, Excel generation, KPI dashboards and automated analytics.

---

## Overview

Many companies still spend hours manually:
- consolidating spreadsheets;
- cleaning duplicated records;
- formatting reports;
- calculating KPIs;
- generating business analytics.

This project automates the entire workflow and generates a clean business-ready Excel report automatically.

---

## Features

### Data Processing
- Merge multiple Excel spreadsheets automatically
- Remove duplicate records
- Handle inconsistent business data
- Clean invalid rows and empty values
- Standardize formatting
- Normalize business datasets
- Generate consolidated datasets

### Excel Automation
- Generate formatted Excel reports
- Automatic column resizing
- Currency formatting
- Alternating row colors
- Frozen header row
- Automatic filters
- Business-ready spreadsheet styling

### Dashboard & Analytics
- KPI summary dashboard
- Total sales metrics
- Average ticket calculation
- Top-selling products
- Regional performance analysis
- Automated chart generation
- Embedded Excel charts

### Logging & Monitoring
- Centralized logging system
- Execution tracking
- Error handling
- Process monitoring

### Developer Features
- Command-line interface (CLI)
- Configurable input/output paths
- External configuration file
- Modular layered architecture
- Service-oriented structure
- Reusable automation pipeline
- Sample dataset generator
- Separation of concerns
- Reusable business logic

---

## Technologies

- Python
- Pandas
- OpenPyXL
- OpenPyXL Charts
- Argparse
- Logging
- Dataclasses

---

## Project Structure

```text
python-excel-automation/
│
├── config/
│   └── config.json
│
├── data/
│   ├── raw/
│   └── processed/
│
├── logs/
│   └── app.log
│
├── output/
│   └── consolidated_report.xlsx
│
├── screenshots/
│   ├── dashboard.png
│   ├── charts.png
│   └── report.png
│
├── src/
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── logger.py
│   │
│   ├── models/
│   │   └── report_metrics.py
│   │
│   ├── services/
│   │   ├── cleaning_service.py
│   │   ├── processor_service.py
│   │   ├── dashboard_service.py
│   │   ├── chart_service.py
│   │   └── formatting_service.py
│   │
│   ├── utils/
│   │
│   └── main.py
│
├── generate_sample_data.py
├── requirements.txt
├── README.md
├── README_PTBR.md
└── .gitignore
```

---

## Architecture

The project follows a modular service-oriented architecture.

### Core
Infrastructure and application configuration.

### Services
Business logic and automation workflows.

### Models
Structured business entities and metrics.

### Utils
Reusable helper functions and utilities.

This structure improves:
- scalability;
- maintainability;
- readability;
- code reuse.

---

## Data Pipeline

The project follows a complete ETL-style workflow:

```text
Raw Excel Files
        ↓
Data Cleaning
        ↓
Processed Data
        ↓
Consolidated Report
        ↓
Dashboard & Charts
```

### Cleaning Operations

The pipeline automatically handles:
- duplicate removal
- whitespace cleanup
- missing values
- inconsistent capitalization
- invalid records
- business data normalization

---

## Configuration

The application uses an external configuration file:

```text
config/config.json
```

Example:

```json
{
  "input_folder": "data/processed",
  "output_file": "output/consolidated_report.xlsx",
  "sheet_name": "Sales_Data",
  "dashboard_sheet": "Dashboard",
  "top_products_limit": 5
}
```

This approach improves:
- maintainability;
- configurability;
- scalability;
- separation of concerns.

---

## Business Problem

Business teams frequently rely on manual spreadsheet operations for:
- sales reporting;
- financial consolidation;
- operational dashboards;
- inventory tracking;
- KPI generation.

Manual processes are:
- time-consuming;
- error-prone;
- repetitive;
- difficult to scale.

This project automates these workflows using Python-based Excel automation.

---

## Input Example

The application processes multiple Excel spreadsheets containing business sales data.

### Example columns

| Order ID | Date | Customer Name | Product | Category | Quantity | Unit Price | Total Amount | Region |
|---|---|---|---|---|---|---|---|---|

---

## Output Example

The generated report includes:

### Consolidated Data Sheet
- merged spreadsheets
- cleaned records
- duplicate removal
- formatted data
- business-ready tables

### KPI Dashboard
- total sales
- total orders
- average ticket
- top products
- regional performance

### Charts
- sales by region
- sales by category
- product analysis

---

## Demo

![Demo](screenshots/demo.gif)

---

## Screenshots

### Consolidated Report

![Consolidated Report](screenshots/report.png)

### KPI Dashboard

![Dashboard](screenshots/dashboard.png)

### Automated Charts

![Charts](screenshots/charts.png)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/python-excel-automation.git
```

Navigate to the project folder:

```bash
cd python-excel-automation
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Generate Sample Data

Generate realistic RAW business spreadsheets:

```bash
python generate_sample_data.py
```

This command automatically creates realistic and intentionally inconsistent business spreadsheets for testing and demonstration purposes.

---

## Run the Project

### Basic execution

```bash
python src/main.py
```

### Custom execution with CLI arguments

```bash
python src/main.py --input data/processed --output output/report.xlsx
```

---

## Processing Workflow

The automation pipeline will:

1. load raw Excel files;
2. clean inconsistent data;
3. remove duplicate records;
4. standardize business fields;
5. consolidate datasets;
6. generate dashboards and charts;
7. export a business-ready Excel report.

---

## Available CLI Arguments

| Argument | Description |
|---|---|
| --input | Folder containing Excel files |
| --output | Output Excel report path |

---

## Terminal Output Example

```text
2026-05-19 22:14:11 - INFO - Starting Excel automation process
2026-05-19 22:14:11 - INFO - Found 3 Excel files
2026-05-19 22:14:11 - INFO - Processing file: sales_january.xlsx
2026-05-19 22:14:12 - INFO - Duplicates removed: 12
2026-05-19 22:14:12 - INFO - Creating dashboard
2026-05-19 22:14:13 - INFO - Creating charts
2026-05-19 22:14:13 - INFO - Report generated successfully
```

---

## Excel Features

The generated report includes:
- formatted headers
- auto-sized columns
- automatic filters
- frozen top row
- currency formatting
- alternating row colors
- KPI dashboard
- embedded charts
- business-ready styling

---

## Logging

Execution logs are automatically stored at:

```text
logs/app.log
```

Example:

```text
2026-05-19 22:14:11 - INFO - Processing file sales_january.xlsx
2026-05-19 22:14:12 - INFO - Removed 12 duplicate rows
2026-05-19 22:14:13 - INFO - Report exported successfully
```

---

## Software Engineering Practices

- Modular architecture
- Separation of concerns
- Centralized logging
- Reusable services
- Configurable execution
- Error handling
- Clean code organization

---

## Future Improvements

- PDF export
- Email automation
- Interactive dashboard
- Web interface
- Scheduled execution
- Cloud storage integration
- Database integration
- Docker support
- REST API integration
- BI dashboard integration
- Unit testing
- CI/CD pipelines
- Environment variable support

---

## Use Cases

This project can be adapted for:
- financial reporting
- inventory management
- accounting workflows
- operational dashboards
- sales consolidation
- business intelligence pipelines
- data analytics automation
- enterprise reporting

---

## Author

Developed by Rogério Terciotte

Backend and automation developer focused on:
- Python automation
- data extraction
- APIs
- backend systems
- business process automation

---

## License

This project is available for educational and portfolio purposes.