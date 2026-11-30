# Test Report — Sports Booking System

## 1. Test Overview

| Item | Description |
|---|---|
| Project Name | Sports Booking System |
| Test Type | API Testing, UI Testing, Functional Testing |
| Test Framework | pytest |
| API Testing Tool | FastAPI TestClient |
| UI Testing Tool | Playwright |
| Database | SQLite |
| Test Environment | Windows, Python 3.13.14 |
| Test Date | To be confirmed |

## 2. Test Scope

The following functionalities were covered during testing:

- Venue list retrieval and venue search
- Venue detail retrieval
- Booking creation
- Booking time conflict detection
- Booking validation
- Booking list retrieval
- Booking cancellation
- Frontend booking operations
- Frontend conflict handling
- Frontend cancellation

## 3. Test Environment

| Component | Version / Configuration |
|---|---|
| Operating System | Windows |
| Python | 3.13.14 |
| FastAPI | Installed via requirements.txt |
| pytest | Installed in virtual environment |
| Playwright | 1.65.2 |
| Browser | Chromium |
| Database | SQLite |
| IDE | Visual Studio Code |

## 4. Test Execution

### API Tests

Command:

```bash
python -m pytest tests/ -v
```

| Result | Number |
|---|---:|
| Total | 23 |
| Passed | 23 |
| Failed | 0 |
| Status | Passed |

### UI Tests

Command:

```bash
python -m pytest ui_tests/ -v -s
```

| Test Scenario | Result |
|---|---|
| Create a booking through the UI | Passed |
| Handle a booking conflict through the UI | Passed |
| Cancel a booking through the UI | Passed |
| Total | 3 Passed |

## 5. Key Test Results

| Test Area | Key Scenarios | Result |
|---|---|---|
| Venue Management | Retrieve venue list, search venues, retrieve venue details | Passed |
| Booking Creation | Create valid booking, validate booking input | Passed |
| Conflict Detection | Reject overlapping bookings | Passed |
| Boundary Testing | Allow adjacent time slots | Passed |
| Business Rules | Reject bookings for venues under maintenance | Passed |
| Data Validation | Validate booking date, time and required fields | Passed |
| Booking Management | Retrieve bookings and cancel bookings | Passed |
| UI Testing | Create booking, handle conflict, cancel booking | Passed |

## 6. Issues Encountered During Testing

The following issues were encountered and resolved during test development and execution:

| Issue | Cause | Resolution |
|---|---|---|
| Playwright context manager error | `sync_playwright` was not called as a function | Changed to `sync_playwright()` |
| Browser launch failure | Chromium was not installed | Installed Chromium using Playwright |
| UI interaction failure | Missing parentheses in `.click` | Corrected to `.click()` |
| UI locator mismatch | Locator text did not match the actual Chinese punctuation | Updated the locator |
| JSON parsing syntax error | Incorrect dictionary access syntax | Corrected to `.json()["data"]` |
| Python module import error | Virtual environment was not activated | Activated `.venv` before running tests |

These issues were related to test code or environment configuration and were resolved before the final test execution.

## 7. Test Conclusion

The API and UI test suites passed in the final test execution.

The tests verified the main booking workflows, business rules, input validation, conflict detection, and cancellation functionality.

No application defects were identified during the final test execution.

The project demonstrates the ability to design and execute API and UI automated tests, validate business logic, handle test data, troubleshoot test failures, and document test results.

**Final Status: PASS**

