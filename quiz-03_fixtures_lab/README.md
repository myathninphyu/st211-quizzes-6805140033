# Quiz 03: Fixtures Lab README

> **Note:** This folder is named `quiz-03_fixtures_lab` to keep the repository numbering organized and consistent. Originally, I was not so sure if this was Quiz 04 or 05 (I was absent for Quiz 03), and because the other folders were already named without a `quiz-03`, I placed the fixtures lab here as Quiz 03.

## Files Overview

* **`bank.py`** — Defines the `BankAccount` class with `deposit` and `withdraw` methods used by the test files.
* **`conftest.py`** — Defines shared `pytest` fixtures (`empty_account`, `funded_account`, and `sample_users`) available across test files.
* **`test_before.py`** — Tests `BankAccount` deposit and withdrawal by creating the account manually in each test (without fixtures).
* **`test_after.py`** — Tests `BankAccount` deposit, withdrawal, fresh balance, and insufficient funds using a reusable `@pytest.fixture`.
* **`test_db_style.py`** — Uses a `FakeDatabase` `yield` fixture to demonstrate setup (`connect()`) and teardown (`disconnect()`).
* **`test_factory.py`** — Demonstrates a factory fixture (`make_account`) to create independent `BankAccount` instances with custom balances.
* **`test_factory_advanced.py`** — Demonstrates an advanced factory fixture (`make_user`) with default arguments, tracking created objects, and cleanup after `yield`.
* **`test_scope.py`** — Compares `function`-scoped and `module`-scoped fixtures.
* **`test_session.py`** — Demonstrates a `session`-scoped fixture that runs once across tests.
* **`test_shared_a.py`** — Tests `empty_account` and `funded_account` shared from `conftest.py`.
* **`test_shared_b.py`** — Tests `sample_users` and `funded_account` withdrawal shared from `conftest.py`.
* **`test_teardown.py`** — Demonstrates a `yield` fixture using `tmp_path` to create a temporary file and remove it during teardown.

## How to Run the Tests

Navigate into the `quiz-03_fixtures_lab` folder and run:

```bash
python -m pytest
```

To see individual test names and `print()` output from fixture setup, teardown, and scope:

```bash
python -m pytest -v -s
```

## Expected Output

Running `python -m pytest` executes **33 tests** across the 10 test files:

```text
collected 33 items

test_after.py ....                                                       [ 12%]
test_before.py ..                                                        [ 18%]
test_db_style.py ...                                                     [ 27%]
test_factory.py ....                                                     [ 39%]
test_factory_advanced.py ....                                            [ 51%]
test_scope.py ...                                                        [ 60%]
test_session.py ...                                                      [ 69%]
test_shared_a.py ...                                                     [ 78%]
test_shared_b.py ....                                                    [ 90%]
test_teardown.py ...                                                     [100%]

============================== 33 passed in 0.16s ==============================
```