# To-Do List Saved in JSON (EdBytes Python Development - Milestone 4)

A command-line to-do list built with Python's standard library (`json`, `sys`, `pathlib`) that supports `list`, `add`, and `done` while persisting tasks in `tasks.json`.

## What I Changed
- Implemented `load_tasks()` to read `tasks.json` with UTF-8 encoding and return an empty list if the file does not exist yet.
- Implemented `save_tasks()` using `json.dump(tasks, file, indent=2)` after every change.
- Implemented `list`, `add`, and `done` in `main()` with numbering from 1, `[x]`/`[ ]` status marks, and friendly validation for blank titles, non-numeric IDs, and out-of-range task numbers.

## What I Learned
- Checking `DATA_FILE.exists()` before opening lets a CLI app start cleanly on a fresh run without crashing.
- Persisting state in formatted JSON (`indent=2`) keeps saved data readable and easy to inspect.

## Run
```bash
python todo.py list
python todo.py add Practice JSON files
python todo.py done 1
python todo.py add "   "
python todo.py done abc
python todo.py done 99
```

## Sample Session Output
See `session_output.txt` for the full recorded terminal session covering normal usage and error handling.
