# Quiz 01: Roman Activity README

## Files Overview

* **`roman_2.py`** — Converts Roman numerals to integers (`roman_to_number`) and validates Roman numeral syntax and subtraction rules (`validate_roman_rules`).
* **`test_roman_2.py`** — Unit tests covering Roman numeral conversion, valid numerals, and invalid repetition/subtraction cases using `pytest`.

## How to Run the Tests

Navigate into the `quiz-01 Roman Activity` folder and run:

```bash
python -m pytest -v
```

## Expected Output

Running `python -m pytest -v` executes **3 tests** and all should pass:

```text
collected 3 items

test_roman_2.py::test_roman_to_number PASSED                             [ 33%]
test_roman_2.py::test_valid_roman_numerals PASSED                        [ 66%]
test_roman_2.py::test_invalid_roman_numerals PASSED                      [100%]

============================== 3 passed in 0.10s ==============================
```