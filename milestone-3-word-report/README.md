# Word Report from a Text File (EdBytes Python Development - Milestone 3)

A Python CLI script using only the standard library (`collections.Counter`, `pathlib`) that reads a UTF-8 text file, counts lines and words, lists the 5 most common cleaned words, and handles missing files gracefully.

## What I Changed
- Implemented `read_text()` using a `with open(..., encoding="utf-8")` block and a `try/except FileNotFoundError` handler to print a friendly message instead of a traceback.
- Implemented `clean_words()` to split text, lowercase each word, strip `PUNCTUATION` from both ends, and skip empty pieces.
- Implemented `top_words()` using `collections.Counter.most_common(how_many)`.
- Updated `main()` to display line count, word count, and the top 5 cleaned words.

## What I Learned
- Using `with open(..., encoding="utf-8")` safely closes files even if an error happens.
- Catching `FileNotFoundError` gives users a clean, helpful message instead of a confusing crash.

## Run
```bash
python word_report.py
python word_report.py missing.txt
```

## Output
```text
Word report for notes.txt
Lines: 11
Words: 108
Top 5 words:
  the: 8
  and: 6
  reading: 5
  books: 4
  library: 3

Word report for missing.txt
Sorry, the file 'missing.txt' was not found.
```
