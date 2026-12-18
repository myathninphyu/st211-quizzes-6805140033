# Quiz 07: Mock Lab README

## Files Overview

* **`date_utils.py`** — Defines date-related reporting utilities.
* **`notifications.py`** — Defines email notification logic.
* **`payment.py`** — Defines order payment processing logic.
* **`weather.py`** — Defines weather-related functions used in mocking tests.
* **`test_date_utils.py`** — Tests report naming using `patch` for date utilities.
* **`test_notifications.py`** — Tests user notifications using mocks without sending real emails.
* **`test_payment.py`** — Tests order processing by mocking the payment gateway.
* **`test_return_values.py`** — Demonstrates mocking multiple return values and side effects.
* **`test_solution_preview.py`** — Test suite using mock functions for hot and freezing weather cases.
* **`test_user_service.py`** — Tests user service logic by mocking database calls.
* **`test_verify_calls.py`** — Demonstrates verifying mock calls (`assert_called`, `assert_called_once`).
* **`test_weather.py`** — Tests pleasant and cold weather scenarios using `patch`.

## How to Run the Tests

Open PowerShell or VS Code Terminal, navigate into the `quiz-07_mock_lab` folder, and run:

```bash
python -m pytest -v
```

## Pytest Output

Running `python -m pytest -v` executes **11 tests** and all pass (`11 passed in 0.13s`):

```text
collected 11 items

test_date_utils.py::test_report_name PASSED                              [  9%]
test_notifications.py::test_notify_user_without_sending_email PASSED     [ 18%]
test_payment.py::test_order_porcessing PASSED                            [ 27%]
test_return_values.py::test_multiple_return_values PASSED                [ 36%]
test_solution_preview.py::test_hot_weather PASSED                        [ 45%]
test_solution_preview.py::test_freezing_weather PASSED                   [ 54%]
test_user_service.py::test_get_username PASSED                           [ 63%]
test_verify_calls.py::test_was_called PASSED                             [ 72%]
test_verify_calls.py::test_was_alled_once PASSED                         [ 81%]
test_weather.py::test_pleasant_weather PASSED                            [ 90%]
test_weather.py::test_cold_weather PASSED                                [100%]

============================= 11 passed in 0.13s ==============================
```