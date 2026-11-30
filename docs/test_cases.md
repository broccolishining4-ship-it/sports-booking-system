# Sports Booking System — Test Cases

## 1. Document Information

| Item | Description |
|---|---|
| Project | Sports Booking System |
| Document | Test Cases |
| Test Type | API Testing & UI Automation Testing |
| Test Framework | Pytest, Playwright |
| Status | Executed |
| Test Environment | Windows, Python 3.13, SQLite |

---

## 2. API Test Cases

### 2.1 Venue Management

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Priority |
|---|---|---|---|---|---|
| API-VEN-001 | Retrieve venue list | Application is available | Send GET request to `/venues` | Return venue list with successful response | P1 |
| API-VEN-002 | Search venues | Venue data exists | Send search request with a valid keyword | Return matching venues | P1 |
| API-VEN-003 | Retrieve venue details | Venue ID exists | Send GET request to `/venues/{venue_id}` | Return details of the specified venue | P1 |
| API-VEN-004 | Retrieve non-existent venue | Invalid venue ID | Send GET request with an invalid ID | Return appropriate error response | P2 |

### 2.2 Booking Management

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Priority |
|---|---|---|---|---|---|
| API-BKG-001 | Create booking successfully | Venue is open and time slot is available | Submit valid booking data | Booking is created successfully | P1 |
| API-BKG-002 | Book a venue under maintenance | Venue is under maintenance | Submit booking for the maintenance venue | Booking is rejected | P1 |
| API-BKG-003 | Create overlapping booking | An existing booking occupies the requested time | Submit another booking with overlapping time | Booking is rejected with conflict response | P1 |
| API-BKG-004 | Create adjacent booking | Existing booking ends when new booking starts | Submit a booking for an adjacent time slot | Booking is accepted | P1 |
| API-BKG-005 | Book a different venue at the same time | Existing booking is for another venue | Submit booking for a different venue and same time | Booking is accepted | P1 |
| API-BKG-006 | Book on a different date | Existing booking is on another date | Submit booking for the same venue and time on a different date | Booking is accepted | P1 |
| API-BKG-007 | Validate booking time interval | Booking end time is earlier than or equal to start time | Submit invalid time interval | Request is rejected by validation | P1 |
| API-BKG-008 | Validate booking identifiers | Booking IDs are required to be positive | Submit invalid user or venue ID | Request is rejected by validation | P2 |
| API-BKG-009 | Retrieve booking list | Booking records exist | Send GET request to `/bookings` | Return booking records | P1 |
| API-BKG-010 | Cancel booking successfully | Booking record exists | Send DELETE request with valid booking ID | Booking is deleted and success response is returned | P1 |
| API-BKG-011 | Cancel non-existent booking | Booking ID does not exist | Send DELETE request with invalid booking ID | Return appropriate not-found response | P2 |
| API-BKG-012 | Verify booking removal | Booking has been cancelled | Retrieve booking list after cancellation | Cancelled booking is absent from the list | P1 |

---

## 3. UI Automation Test Cases

### 3.1 Booking Workflow

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Priority |
|---|---|---|---|---|---|
| UI-BKG-001 | Create booking through UI | Web application is running | Open page, fill booking form, submit | Success message is displayed and booking appears in the list | P1 |
| UI-BKG-002 | Reject overlapping booking through UI | A booking already exists for the same venue and date | Submit another booking with an overlapping time interval | Conflict message is displayed and booking is rejected | P1 |
| UI-BKG-003 | Cancel booking through UI | A booking has been created | Click the cancel button for the booking | Cancellation message is displayed and booking disappears from the list | P1 |

---

## 4. Test Execution Summary

| Test Type | Test Scope | Execution Result |
|---|---|---|
| API Testing | Venue management, booking creation, validation, conflict detection, cancellation, and retrieval | Passed |
| UI Automation | Booking creation, conflict handling, and cancellation workflows | Passed |
| API Test Framework | Pytest + FastAPI TestClient | Passed |
| UI Automation Framework | Pytest + Playwright | Passed |

All executed API and UI automated tests passed during the final verification.

---

## 5. Test Design Techniques

The following test design techniques were used:

- **Positive Testing:** Verify that valid booking requests can be processed successfully.
- **Negative Testing:** Verify that invalid requests and conflicting bookings are rejected.
- **Boundary Testing:** Verify booking time interval boundaries, including adjacent time slots.
- **State Validation:** Verify that booking records are created, retrieved, and deleted correctly.
- **End-to-End Testing:** Verify complete user workflows through the browser interface.

---

## 6. Notes

- API test cases are executed using Pytest and FastAPI TestClient.
- UI test cases are automated using Playwright.
- The SQLite database is used for data persistence.
- Test data should be cleaned up or isolated to prevent interference between repeated test runs.
- Test case IDs are documentation identifiers and do not necessarily correspond to Python test function names.
