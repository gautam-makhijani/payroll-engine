# HR & Payroll Management System

## Overview

This project is a backend-based HR & Payroll Management System developed using FastAPI, SQLAlchemy, and SQLite. It provides REST APIs to manage employees, attendance, leave requests, payroll, employment contracts, work shifts, payslips, and authentication.

---

## Features

- Employee Management (CRUD)
- Attendance Management
- Leave Management
- Payroll Generation
- Employment Contract Management
- Shift Management
- Payslip Generation
- Authentication (Login API)

---

## Technology Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn

---

## Project Structure

```
payroll-engine/
│
├── app/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── database.py
│   └── main.py
│
├── requirements.txt
├── README.md
├── payroll.db
└── venv/
```

---

## Installation

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Server

```bash
uvicorn app.main:app --reload
```

### Open Swagger API Documentation

```
http://127.0.0.1:8000/docs
```

---

## API Modules

### Employee
- Create Employee
- View Employees
- Update Employee
- Delete Employee

### Attendance
- Mark Attendance
- View Attendance

### Leave
- Apply Leave
- View Leave Requests

### Payroll
- Generate Payroll
- View Payroll
- Generate Payslip

### Employment Contract
- Create Contract
- View Contracts

### Shift
- Create Shift
- View Shifts

### Authentication
- Login API

---

## Database

SQLite (`payroll.db`)

---

## Author

**Gautam Makhijani**