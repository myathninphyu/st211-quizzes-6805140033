# st211-quizzes-6805140033

This repository contains all practical sessions and quiz labs for **ST211: Automated Software Testing**, completed during lecture time together with the lecturer.

## Repository Structure

| Folder | Topic / Description | Latest Test Result |
| :--- | :--- | :--- |
| **[`quiz-01 Roman Activity`](./quiz-01%20Roman%20Activity)** | Roman numeral conversion and rule validation (`roman_2.py`, `test_roman_2.py`). | `3 passed in 0.10s` |
| **[`quiz-02_Bank_Activity`](./quiz-02_Bank_Activity)** | Lab 2 bank exercise (class activity from 7 SEP 2026) comparing bad/dependent vs. named and correct/independent `pytest` tests (`solution_bank.py`, `test_bad_bank.py`, `test_bad_bank_dependent.py`, `test_named_bank.py`, `test_solution_bank.py`, `test_solution_independent.py`). | `11 passed in 0.06s` |
| **[`quiz-03_fixtures_lab`](./quiz-03_fixtures_lab)** | `pytest` fixtures lab covering basic setup, shared `conftest.py` fixtures, scopes (`function`, `module`, `session`), `yield` teardown, and factory fixtures. *(Named `quiz-03` to keep folder numbering consistent.)* | `33 passed in 0.16s` |
| **[`quiz-04`](./quiz-04)** | Boundary and validation testing for letter grades, email addresses, and ages (`grades.py`, `validators.py`, `test_grades.py`, `test_positives.py`, `test_negatives.py`). *(Renamed from `lab_3_practical`.)* | `1 failed, 12 passed in 0.16s` |
| **[`quiz-05`](./quiz-05)** | Collections, floating-point assertions, custom markers (`pytest.ini`), shopping cart tests, `skip`, and `xfail`/`xpass`. | `15 passed, 1 skipped, 1 xfailed, 1 xpassed in 0.22s` |
| **[`quiz-06_param_lab`](./quiz-06_param_lab)** | Parameterization lab covering `@pytest.mark.parametrize`, CSV/JSON data-driven tests, parameterized fixtures, custom IDs, and `pytest.param` marks. | `54 passed, 1 xfailed in 0.60s` |
| **[`quiz-07_mock_lab`](./quiz-07_mock_lab)** | Mocking and patching lab (`unittest.mock`) for date utilities, notifications, payments, weather, return values, and call verification. | `11 passed in 0.13s` |
| **[`quiz-08_coverage_lab`](./quiz-08_coverage_lab)** | Code coverage lab using `pytest-cov` for line and branch coverage (`access.py`, `shipping.py`). *(Not fully completed as the class ended after finishing the lecture file before the final exam.)* | `9 passed` (**100%** line & branch coverage) |

## Environment

* **OS:** Windows (`win32`)
* **Python:** `3.13.15`
* **Testing Framework:** `pytest-9.1.1` (with `pytest-cov` `7.1.0` and `pluggy-1.7.0`)

## How to Run Tests

Navigate into any quiz folder and run:

```bash
python -m pytest -v
```

For `quiz-08_coverage_lab`, run with coverage:

```bash
python -m pytest --cov=. --cov-report=term-missing
```