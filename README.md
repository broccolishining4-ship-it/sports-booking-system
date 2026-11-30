# Sports Booking System — QA Automation Project

## 1. Project Overview

Sports Booking System is a web application that allows users to view sports venues, create bookings, check booking availability, and cancel bookings.

This project was developed to practice software testing and QA automation, covering API testing, database validation, and browser-based UI testing.

## 2. Tech Stack

- **Backend:** Python, FastAPI
- **Database:** SQLite
- **ORM:** SQLAlchemy
- **API Testing:** Pytest, FastAPI TestClient
- **UI Automation:** Playwright
- **Frontend:** HTML, JavaScript
- **Tools:** Swagger UI, VS Code

## 3. Features

- View available sports venues
- Search venues
- View venue details
- Create bookings
- Validate booking time intervals
- Prevent overlapping bookings for the same venue and date
- Cancel bookings
- Persist booking records using SQLite
- Provide a browser-based booking interface

## 4. Testing Scope

### API Testing

Automated API tests cover:

- Venue retrieval and search
- Venue detail retrieval
- Booking creation
- Invalid booking input validation
- Venue availability validation
- Booking conflict detection
- Booking cancellation
- Booking data persistence and retrieval

### UI Automation Testing

Playwright tests cover the following user workflows:

| Test Scenario | Expected Result |
|---|---|
| Create a booking | Booking is created successfully and displayed on the page |
| Create an overlapping booking | System rejects the booking and displays a conflict message |
| Cancel a booking | Booking is cancelled successfully and removed from the displayed list |

## 5. Project Structure

```text
sports-booking-system/
├── docs/
│   ├── test_cases.md
│   └── test_report.md
├── static/
│   └── index.html
├── tests/
│   ├── conftest.py
│   └── test_venues.py
├── ui_tests/
│   ├── test_booking_conflict_ui.py
│   ├── test_booking_ui.py
│   └── test_cancel_booking_ui.py
├── .gitignore
├── README.md
├── create_tables.py
├── database.py
├── main.py
├── models.py
└── requirements.txt
```

## 6. Setup and Installation

### Clone the repository

```bash
git clone <your-repository-url>
cd sports-booking-system
```

### Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install fastapi uvicorn sqlalchemy pytest httpx playwright
```

### Install Playwright browser

```powershell
python -m playwright install chromium
```

## 7. Run the Application

Start the FastAPI server:

```powershell
python -m uvicorn main:app --reload
```

Application URLs:

- Web interface: http://127.0.0.1:8000/ui/
- Swagger API documentation: http://127.0.0.1:8000/docs

## 8. Run Automated Tests

### Run API tests

Stop the running server if necessary, then execute:

```powershell
python -m pytest tests/ -v
```

### Run UI automation tests

Start the application server first, then execute in another terminal:

```powershell
python -m pytest ui_tests/ -v -s
```

## 9. Key Test Scenarios

### Booking Conflict Validation

The system checks whether a new booking overlaps with an existing booking for the same venue and date.

Two bookings are considered conflicting when their time intervals overlap.

The test verifies that the application rejects overlapping bookings and returns an appropriate error message.

### Booking Cancellation

The test verifies that:

1. A booking can be created successfully.
2. The user can cancel the booking through the UI.
3. A cancellation success message is displayed.
4. The cancelled booking is no longer displayed in the booking list.

## 10. What I Learned

- Designing API test cases based on business rules
- Using Pytest fixtures to manage test setup and teardown
- Testing REST APIs with FastAPI TestClient
- Validating API responses and error handling
- Working with SQLite and SQLAlchemy
- Understanding database persistence
- Writing browser automation tests with Playwright
- Locating web elements and interacting with forms
- Validating frontend behavior and business workflows
- Debugging test failures and environment configuration issues

## 11. Future Improvements

- Add CI automation using GitHub Actions
- Improve test data management and isolation
- Add more boundary-value and negative test cases
- Generate automated test reports
- Improve UI test reliability with reusable fixtures
