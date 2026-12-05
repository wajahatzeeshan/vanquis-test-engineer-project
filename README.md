# Banking Data Quality & Test Automation Framework

## 1. Project Overview

This project demonstrates a data quality and test automation framework for a synthetic UK banking dataset.

The framework uses Python, Pandas, Microsoft SQL Server and Pytest to validate banking data, identify data integrity issues and automate data quality checks.

The source datasets are generated using the Synthetic Bank Dataset.

## 2. Technology Stack
Technology	Purpose
Python	Validation and automation
Pandas	CSV data inspection and profiling
Microsoft SQL Server	Relational database
SQL	Data quality and reconciliation queries
PyODBC	Python-to-SQL Server connectivity
Pytest	Automated testing
Git / GitHub	Version control

## 3. Project Structure
```
vanquis-test-engineer-project/
│
├── data/
│   └── source/
│       ├── customers.csv
│       ├── accounts.csv
│       ├── transactions.csv
│       ├── cards.csv
│       ├── loans.csv
│       ├── merchants.csv
│       └── subscriptions.csv
│
├── python/
│   ├── db_connection.py
│   ├── inspect_data.py
│   └── validate_data.py
│
├── sql/
│   ├── 01_data_quality_tests
│   └── validation_queries.sql
│
├── tests/
│   ├── test_accounts.py
│   ├── test_customers.py
│   ├── test_database.py
│   ├── test_negative_testing.py
│   └── test_transactions.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 4. Dataset Description

The project uses seven synthetic banking datasets:

Dataset	Description
Customers	Customer demographic and financial information
Accounts	Banking account details and balances
Transactions	Financial transactions and payment information
Cards	Debit and credit card information
Loans	Customer loan information
Merchants	Merchant reference data
Subscriptions	Recurring payment information

## 5. Current Implementation
### 5.1 Data Profiling

Implemented using Pandas.

CSV file existence checks.
Record count inspection.
Column identification.
Missing value detection.
Duplicate record detection.
Duplicate business key detection.
### 5.2 Data Quality Validation

Implemented in python/validate_data.py.

Primary key validation.
Missing primary key detection.
Duplicate primary key detection.
Foreign key validation.
Orphan record detection.
Customer/account relationship consistency.
### 5.3 Database Connectivity

Implemented using PyODBC.

SQL Server connectivity.
Windows trusted authentication.
Database connection verification.
### 5.4 Automated Testing

Implemented using Pytest.

Customer data tests.
Account data tests.
Transaction data tests.
Database connectivity tests.
Negative testing scenarios.

## 6. Prerequisites
Windows
Python 3.10 or later
Microsoft SQL Server
SQL Server Management Studio (SSMS)
Microsoft ODBC Driver 18 for SQL Server

## 7. Installation
### 7.1 Clone the Repository
bash
git clone git@github.com:wajahatzeeshan/vanquis-test-engineer-project.git
cd vanquis-test-engineer-project

### 7.2 Create a Virtual Environment
powershell
python -m venv .venv
.venv\Scripts\activate

### 7.3 Install Dependencies
bash
pip install -r requirements.txt

## 8. Database Configuration
### 8.1 Create the Database

Execute the following SQL in SQL Server Management Studio:

sql
CREATE DATABASE BankingTestDB;

### 8.2 Configure Database Connection

Configure the connection settings in python/db_connection.py to match your SQL Server instance.

The current implementation uses Windows Trusted Authentication.

## 9. Running the Project
### 9.1 Inspect Source Data
bash
python python/inspect_data.py

### 9.2 Run Data Quality Validation
bash
python python/validate_data.py

### 9.3 Verify Database Connectivity
bash
python python/db_connection.py

### 9.4 Run Automated Tests
bash
python -m pytest -v

## 10. Future Enhancements
SQL-based data quality validation.
Transaction balance reconciliation.
Financial business-rule validation.
UK IBAN checksum validation.
FX calculation validation.
Automated test reporting.
Data quality metrics and dashboards.
Source-to-target reconciliation.

## 11. Project Objective

The objective is to demonstrate practical data test engineering skills through automated validation of synthetic banking datasets.

The project focuses on data integrity, relational consistency, financial data quality, negative testing and repeatable automated test execution.