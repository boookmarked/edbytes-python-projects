# How to run this pack

1. Install Python 3.10 or newer from python.org (free).
2. From a terminal opened inside this folder, run `python word_report.py` (Windows: `py -3 word_report.py`).
3. As supplied, the script prints a reminder because `read_text()` is not written yet.
4. When your report works, test a missing file: `python word_report.py no-such-file.txt`.

Counting rules for this task:
- A line is any line in the file, including a blank one.
- A word is any piece of text between spaces or line breaks.
- For the top five, lowercase each word and strip the characters in `PUNCTUATION` from both ends, so `Library:` and `library` count as the same word.

notes.txt is invented. Do not put passwords, tokens or API keys in any code you share.
