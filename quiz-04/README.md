# Quiz 04 README

> **Note:** Renamed from `lab_3_practical` to `quiz-04` to keep the repository numbering organized.Honestly, I'm not sure if this is lab 03 or 04.

## Files Overview

* **`grades.py`** — Defines `letter_grade(score)` to convert numeric scores (0–100) into letter grades (`A`, `B`, `C`, `F`) and raise a `ValueError` for out-of-range scores.
* **`test_grades.py`** — Boundary and range tests for `letter_grade` (`0`, `59`, `60`, `79`, `80`, `100`, and `-1`).
* **`validators.py`** — Defines `validate_email(email)` and `validate_age(age)` with regex matching, type checking, and range validation.
* **`test_positives.py`** — Positive tests for valid emails (including subdomains) and valid/boundary ages (`0`, `25`, `150`).
* **`test_negatives.py`** — Negative tests verifying `ValueError` and `TypeError` are raised for invalid emails and ages.

## How to Run the Tests

Navigate into the `quiz-04` folder and run:

```bash
python -m pytest -v
```

## Pytest Output

Running `python -m pytest -v` executes **13 tests** (`12 passed`, `1 failed` in `0.16s`):

```text
collected 13 items

test_grades.py::test_boundary_a_grade PASSED                             [  7%]
test_grades.py::test_boundary_pass_fail PASSED                           [ 15%]
test_grades.py::test_minimum_valid PASSED                                [ 23%]
test_grades.py::test_maximum_valid PASSED                                [ 30%]
test_grades.py::test_below_minimum_invalid FAILED                        [ 38%]
test_negatives.py::test_email_without_at_rejected PASSED                 [ 46%]
test_negatives.py::test_email_without_domain_rejected PASSED             [ 53%]
test_negatives.py::test_negative_age_rejected PASSED                     [ 61%]
test_negatives.py::test_age_as_string_rejected PASSED                    [ 69%]
test_positives.py::test_valid_email_accepted PASSED                      [ 76%]
test_positives.py::test_valid_email_with_subdomain PASSED                [ 84%]
test_positives.py::test_valid_age_accepted PASSED                        [ 92%]
test_positives.py::test_boundary_ages_accepted PASSED                    [100%]

=========================== short test summary info ===========================
FAILED test_grades.py::test_below_minimum_invalid - ValueError: Score must be 0-100
======================== 1 failed, 12 passed in 0.16s =========================
```

### Note on the Failed Test

`test_grades.py::test_below_minimum_invalid` fails because it asserts `letter_grade(-1) == 'Invalid score'`, whereas `grades.py` raises `ValueError("Score must be 0-100")` for scores below `0`.