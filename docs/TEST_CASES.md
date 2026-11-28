# EventNest – Software Testing and Test Cases

## 1. Introduction
This document describes the functional test cases used to verify the EventNest application.

## 2. Test Cases

| Test ID | Feature | Test Scenario | Expected Result |
|---|---|---|---|
| TC01 | Registration | Register with valid details | Account should be created |
| TC02 | Registration | Register with invalid details | Validation message should appear |
| TC03 | Login | Login with valid credentials | User should access the dashboard |
| TC04 | Login | Login with incorrect credentials | Login should be rejected |
| TC05 | Event | Create an event with valid details | Event should be created |
| TC06 | Event | Edit an existing event | Updated details should appear |
| TC07 | Event | Delete an event | Event should be removed |
| TC08 | Gift | Add a gift to an event | Gift should appear in the wishlist |
| TC09 | Gift | Edit gift details | Updated gift details should appear |
| TC10 | Reservation | Reserve an available gift | Gift should be marked as reserved |
| TC11 | Contribution | Submit a valid contribution | Contribution progress should update |
| TC12 | Dashboard | Open the dashboard | Relevant event information should display |

## 3. Testing Approach

- Functional testing
- Input validation testing
- Authentication testing
- Event management testing
- Gift reservation testing
- Contribution workflow testing

## 4. Test Execution

Execute each test case against the running EventNest application. Record the actual result and mark the test as PASS or FAIL.

## 5. Conclusion

The test cases help verify the main functional workflows of EventNest and provide a structured approach to application testing.