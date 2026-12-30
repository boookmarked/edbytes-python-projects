# Unit Testing and Bug Fix (EdBytes Python Development - Milestone 5)

Unit tests written with Python's built-in `unittest` module for `loans.py`, catching and fixing the planted off-by-one bug in `can_borrow()`.

## The Bug I Found
In `loans.py`, `can_borrow(current_loans)` had:
```python
return current_loans <= MAX_LOANS
```
Because `MAX_LOANS` is `3`, a member who already holds 3 books should not be allowed to borrow another one. The `<=` let them borrow a 4th book. My boundary test `test_cannot_borrow_at_limit` failed (`AssertionError: True is not false`), pointing straight to the problem.

Changing `<=` to `<` fixed it:
```python
return current_loans < MAX_LOANS
```

## Tests Added in `test_loans.py`
- `test_can_borrow_below_limit` (2 loans -> `True`)
- `test_cannot_borrow_at_limit` (3 loans -> `False`)
- `test_negative_loans_raises_error` (-1 -> raises `ValueError`)
- `test_days_late_when_overdue` (4 days late -> `4`)
- `test_days_late_when_on_time` (same day -> `0`)

## What I Learned
Testing boundary values (like `current_loans == MAX_LOANS`) catches subtle off-by-one bugs (`<=` vs `<`) that normal test cases miss.

## Run
```bash
python -m unittest -v
```

## Final Output
```text
Ran 7 tests in 0.001s

OK
```
See `test_output.txt` for the full passing run.
