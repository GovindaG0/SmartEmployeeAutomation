# Employee Automation System

A Python-based automation project that manages employee data, generates reports, sends reports via email, and maintains application logs.

---

## Features

* Load employee data from a CSV file
* Calculate:

  * Total employees
  * Highest salary
  * Lowest salary
  * Average salary
* Generate a text report (`report.txt`)
* Email the report with the employee CSV attached
* Maintain application logs using Python's `logging` module
* Interactive command-line menu

---

## Project Structure

```text
Employee_Automation/
│
├── employees.csv          # Employee data
├── employee_service.py    # Employee-related operations
├── report_generator.py    # Generates employee report
├── email_service.py       # Sends report via email
├── logger.py              # Logging configuration
├── config.py              # Application configuration
├── utils.py               # Utility/helper functions (optional)
├── main.py                # Main menu
├── report.txt             # Generated report
├── requirements.txt       # Project dependencies
├── README.md              # Project documentation
│
└── logs/
    └── automation.log     # Application logs
```

---

## Requirements

* Python 3.10 or later

Install the required packages:

```bash
pip install -r requirements.txt
```

Example `requirements.txt`

```text
pandas
```

---

## Employee CSV Format

```csv
id,name,department,salary
1,Amit,IT,50000
2,Priya,HR,45000
3,Rahul,Finance,70000
4,Neha,IT,60000
5,Karan,Sales,40000
```

---

## Modules

### Module 1 – Employee Data

Stores employee information in `employees.csv`.

---

### Module 2 – Employee Service

Responsibilities:

* Load employee data
* Count employees
* Find highest salary
* Find lowest salary
* Calculate average salary

Functions:

* `load_employees()`
* `employee_count()`
* `highest_salary()`
* `lowest_salary()`
* `average_salary()`

---

### Module 3 – Report Generator

Creates a report containing:

* Report generation date
* Total employees
* Highest salary
* Lowest salary
* Average salary

Output:

```text
Employee Report
Generated: 02 July 2026

----------------------------

Total Employees : 5

Highest Salary : Rahul - ₹70000

Lowest Salary : Karan - ₹40000

Average Salary : ₹53000.00
```

---

### Module 4 – Email Service

Responsibilities:

* Read `report.txt`
* Attach `employees.csv`
* Send email using SMTP

Function:

* `send_report()`

---

### Module 5 – Logger

Uses Python's `logging` module.

Logs:

* Employee loading
* Report generation
* Email sending
* Errors
* Application start and exit

Example:

```python
logging.info("Report generated successfully.")
logging.error("Email sending failed.")
```

---

### Module 6 – Main Menu

```text
======== Employee Automation ========

1. Load Employees
2. Generate Report
3. Send Email
4. Exit
```

---

## Running the Project

Run the application using:

```bash
python main.py
```

---

## Sample Workflow

1. Load employee data.
2. Generate the employee report.
3. Save the report as `report.txt`.
4. Send the report by email.
5. Check logs in `logs/automation.log`.

---

## Logging

Example log entries:

```text
02-07-2026 20:15:02 | INFO | Employees loaded successfully
02-07-2026 20:15:08 | INFO | Report generated successfully
02-07-2026 20:15:15 | INFO | Email sent successfully
```

---

## Technologies Used

* Python
* Pandas
* CSV
* SMTP
* EmailMessage
* Logging

---

## Future Enhancements

* Export reports to PDF
* Excel report generation
* Employee search and filtering
* Department-wise reports
* Scheduler for automatic report emails
* Graphical User Interface (GUI)
* Database integration (SQLite/MySQL)

---

## Author

**Govind Gadekar**
