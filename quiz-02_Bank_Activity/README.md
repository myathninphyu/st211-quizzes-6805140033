# Quiz 02

This folder contains the pratical session for Lab 2, implementation, and tests for class activity we did on 7 SEP 2026.

## Included Files
- `bank.py`: Defines the base bank module/class used by the test files.
- `solution_bank.py`: Solution implementation for the bank exercise.
- `test_bad_bank.py`: Bad practice Pytest test suite for testing the bank functions.
- `test_bad_bank_dependent.py`: Bad Pytest test with dependent bank fucntions.
- `test_solution_bank.py`: Correct Pytest test file with correct pracitce.
- `test_solution_independent.py`: Another correct Pytest test file with two independent function testing.

## How to Run
```bash
python solution_bank.py
python test_bad_bank.py
python test_bad_bank_dependent.py
python test_solution_bank.py
python test_solution_independent.py

## Pytest Output

Running `pytest -v` executes **11 tests** and all pass (`11 passed in 0.06s`):

```text
collected 11 items

test_bad_bank.py::test_deposit_increase_balance PASSED                   [  9%]
test_bad_bank_dependent.py::test_a_deposit PASSED                        [ 18%]
test_bad_bank_dependent.py::test_b_withdraw PASSED                       [ 27%]
test_named_bank.py::test_deposti_positve_amount_increases_balance PASSED [ 36%]
test_named_bank.py::test_deposit_negative_amount_raises_value_error PASSED [ 45%]
test_named_bank.py::test_withdraw_more_than_balance_raises_value_error PASSED [ 54%]
test_named_bank.py::test_withdraw_exact_balance_leaves_zero PASSED       [ 63%]
test_solution_bank.py::test_deposit_increase_balance PASSED              [ 72%]
test_solution_bank.py::test_withdraw_decrease_balance PASSED             [ 81%]
test_solution_independent.py::test_deposit_independent PASSED            [ 90%]
test_solution_independent.py::test_withdraw_independent PASSED           [100%]

============================= 11 passed in 0.06s ==============================
