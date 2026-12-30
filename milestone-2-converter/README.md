# Unit Converter (EdBytes Python Development - Milestone 2)

A menu-driven CLI unit converter built using Python functions and only the standard library.

## What I Changed
- Implemented `celsius_to_fahrenheit`, `km_to_miles`, and `kg_to_pounds` so each returns a numeric value without printing.
- Updated `read_number()` with a `while True` + `try/except ValueError` loop to reject blank or non-numeric input gracefully.
- Added menu validation in `main()` for invalid choices and formatted output to 2 decimal places with units (`F`, `miles`, `lb`).

## What I Learned
- Returning values from pure functions (instead of printing inside them) makes them easy to test automatically with a check script.
- Handling `ValueError` in a loop prevents tracebacks on bad user input.

## Run & Check
```bash
python converter.py
python check_converter.py
```

## Check Output
```text
PASS 100 C to F -> 212.0
PASS -40 C to F -> -40.0
PASS 0 C to F -> 32.0
PASS 10 km to miles -> 6.21371
PASS 0 km to miles -> 0.0
PASS 5 kg to pounds -> 11.0231
6 of 6 checks passed.
```
