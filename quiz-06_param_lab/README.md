# Quiz 06: Parameterization Lab README

## Files Overview

* **`discount.py`** — Implements discount calculation functions used in parameterized tests.
* **`logins.csv`** — CSV dataset containing username, password, and expected result cases for login validation.
* **`mathutils.py`** — Math utility module (even/odd, factorial, square, etc.) used in parameterization tests.
* **`test_browsers.py`** — Demonstrates a parameterized browser fixture across `chrome`, `firefox`, and `safari`.
* **`test_cases.json`** — JSON dataset for string uppercase validation test cases.
* **`test_csv_driven.py`** — CSV-driven parameterized tests for login validation using `logins.csv`.
* **`test_data_driven.py`** — JSON-driven parameterized tests for string uppercase conversion using `test_cases.json`.
* **`test_default_ids.py`** — Demonstrates `pytest`'s default generated test IDs in parameterized tests.
* **`test_discount.py`** — Parameterized test suite verifying discount calculations.
* **`test_discount_errors.py`** — Negative parameterized tests verifying exceptions for invalid discount percentages.
* **`test_factorial.py`** — Parameterized test suite for factorial calculations (`0`–`5`).
* **`test_multi.py`** — Demonstrates combining multiple `@pytest.mark.parametrize` decorators to test input combinations.
* **`test_param.py`** — Parameterized tests for even and odd number checks in `mathutils.py`.
* **`test_param_fixture.py`** — Demonstrates a parameterized database connection fixture (`sqlite`, `postgres`, `mysql`).
* **`test_param_ids.py`** — Demonstrates custom readable test IDs (`ids=...`) for discount parameterization tests.
* **`test_param_marks.py`** — Demonstrates `pytest.param` marks with custom IDs and `xfail` for a known bug.
* **`validate.py`** — Login validation utility function used by `test_csv_driven.py`.

## How to Run the Tests

Navigate into the `quiz-06_param_lab` folder and run:

```bash
python -m pytest -v
```

## Pytest Output

Running `python -m pytest -v` executes **55 tests** (`54 passed`, `1 xfailed` in `0.60s`):

```text
collected 55 items

test_browsers.py::test_page_load[chrome] PASSED                          [  1%]
test_browsers.py::test_page_load[firefox] PASSED                         [  3%]
test_browsers.py::test_page_load[safari] PASSED                          [  5%]
test_browsers.py::test_button_clickable[chrome] PASSED                   [  7%]
test_browsers.py::test_button_clickable[firefox] PASSED                  [  9%]
test_browsers.py::test_button_clickable[safari] PASSED                   [ 10%]
test_csv_driven.py::test_login_validation[admin-admin123-True] PASSED    [ 12%]
test_csv_driven.py::test_login_validation[hacker--False] PASSED          [ 14%]
test_csv_driven.py::test_login_validation[-nopassword-False] PASSED      [ 16%]
test_data_driven.py::test_uppercase[hello-HELLO] PASSED                  [ 18%]
test_data_driven.py::test_uppercase[world-WORLD] PASSED                  [ 20%]
test_data_driven.py::test_uppercase[PyTest-PYTEST] PASSED                [ 21%]
test_data_driven.py::test_uppercase[123abc-123ABC] PASSED                [ 23%]
test_default_ids.py::test_user_has_name[alice-adult] PASSED              [ 25%]
test_default_ids.py::test_user_has_name[bob-adult] PASSED                [ 27%]
test_discount.py::test_apply_discount[100-0-100] PASSED                  [ 29%]
test_discount.py::test_apply_discount[100-50-50] PASSED                  [ 30%]
test_discount.py::test_apply_discount[100-100-0] PASSED                  [ 32%]
test_discount.py::test_apply_discount[200-25-150] PASSED                 [ 34%]
test_discount.py::test_apply_discount[80-10-72] PASSED                   [ 36%]
test_discount_errors.py::test_invalid_percent_raises[-1] PASSED          [ 38%]
test_discount_errors.py::test_invalid_percent_raises[-50] PASSED         [ 40%]
test_discount_errors.py::test_invalid_percent_raises[101] PASSED         [ 41%]
test_discount_errors.py::test_invalid_percent_raises[200] PASSED         [ 43%]
test_factorial.py::test_factorial[0-1] PASSED                            [ 45%]
test_factorial.py::test_factorial[1-1] PASSED                            [ 47%]
test_factorial.py::test_factorial[2-2] PASSED                            [ 49%]
test_factorial.py::test_factorial[3-6] PASSED                            [ 50%]
test_factorial.py::test_factorial[4-24] PASSED                           [ 52%]
test_factorial.py::test_factorial[5-120] PASSED                          [ 54%]
test_multi.py::test_combinations[10-1] PASSED                            [ 56%]
test_multi.py::test_combinations[10-2] PASSED                            [ 58%]
test_multi.py::test_combinations[10-3] PASSED                            [ 60%]
test_multi.py::test_combinations[20-1] PASSED                            [ 61%]
test_multi.py::test_combinations[20-2] PASSED                            [ 63%]
test_multi.py::test_combinations[20-3] PASSED                            [ 65%]
test_param.py::test_even_numbers[2] PASSED                               [ 67%]
test_param.py::test_even_numbers[4] PASSED                               [ 69%]
test_param.py::test_even_numbers[6] PASSED                               [ 70%]
test_param.py::test_even_numbers[8] PASSED                               [ 72%]
test_param.py::test_even_numbers[100] PASSED                             [ 74%]
test_param.py::test_odd_numbers[1] PASSED                                [ 76%]
test_param.py::test_odd_numbers[3] PASSED                                [ 78%]
test_param.py::test_odd_numbers[5] PASSED                                [ 80%]
test_param.py::test_odd_numbers[7] PASSED                                [ 81%]
test_param.py::test_odd_numbers[99] PASSED                               [ 83%]
test_param_fixture.py::test_database_connection[sqlite] PASSED           [ 85%]
test_param_fixture.py::test_database_connection[postgres] PASSED         [ 87%]
test_param_fixture.py::test_database_connection[mysql] PASSED            [ 89%]
test_param_ids.py::test_apply_discount[no_discount] PASSED               [ 90%]
test_param_ids.py::test_apply_discount[half_off] PASSED                  [ 92%]
test_param_ids.py::test_apply_discount[free] PASSED                      [ 94%]
test_param_marks.py::test_square[two_squared] PASSED                     [ 96%]
test_param_marks.py::test_square[three_squared] PASSED                   [ 98%]
test_param_marks.py::test_square[known_bug] XFAIL                        [100%]

======================== 54 passed, 1 xfailed in 0.60s ========================
```