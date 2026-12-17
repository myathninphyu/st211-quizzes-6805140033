# Quiz 05 README

## Files Overview

* **`pytest.ini`** — Configuration file registering custom `pytest` markers.
* **`shopping.py`** — Implements the core shopping cart module logic.
* **`test_collections.py`** — Tests list equality/contents, dictionary equality, and set operations.
* **`test_floats.py`** — Tests floating-point precision and assertions.
* **`test_markers.py`** — Demonstrates test organization using custom `pytest` markers.
* **`test_shopping.py`** — Unit tests for `TestShoppingCart` (empty cart, total calculation, and adding items).
* **`test_skips.py`** — Demonstrates skipping tests (`skip` / conditional skip for Python version).
* **`test_xfail.py`** — Demonstrates expected failure (`xfail`) and unexpected pass (`xpass`) test cases.

## How to Run the Tests

Navigate into the `quiz-05` folder and run:

```bash
python -m pytest -v
```

## Pytest Output

Running `python -m pytest -v` executes **18 tests** (`15 passed`, `1 skipped`, `1 xfailed`, `1 xpassed` in `0.22s`):

```text
configfile: pytest.ini
plugins: cov-7.1.0
collected 18 items

test_collections.py::test_list_equality PASSED                           [  5%]
test_collections.py::test_list_contents PASSED                           [ 11%]
test_collections.py::test_dict_equality PASSED                           [ 16%]
test_collections.py::test_set_operations PASSED                          [ 22%]
test_floats.py::test_float_precision PASSED                              [ 27%]
test_floats.py::test_float_without_approx_fail PASSED                    [ 33%]
test_markers.py::test_critical_login PASSED                              [ 38%]
test_markers.py::test_critical_checkout PASSED                           [ 44%]
test_markers.py::test_full_report_generation PASSED                      [ 50%]
test_markers.py::test_old_bug_stays_fixed PASSED                         [ 55%]
test_shopping.py::TestShoppingCart::test_new_cart_is_empty PASSED        [ 61%]
test_shopping.py::TestShoppingCart::test_new_cart_total_is_zero PASSED   [ 66%]
test_shopping.py::TestShoppingCart::test_add_item_increases_count PASSED [ 72%]
test_shopping.py::TestShoppingCart::test_total_sums_prices PASSED        [ 77%]
test_skips.py::test_future_feature SKIPPED (Feature not implemented yet) [ 83%]
test_skips.py::test_needs_modern_python PASSED                           [ 88%]
test_xfail.py::test_known_broken_feature XFAIL (Known bug #123, fix pending) [ 94%]
test_xfail.py::test_actually_works_now XPASS                             [100%]

============= 15 passed, 1 skipped, 1 xfailed, 1 xpassed in 0.22s =============
```