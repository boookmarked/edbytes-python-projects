import sys
from collections import Counter
from pathlib import Path

PUNCTUATION = ".,!?;:\"()"
DEFAULT_FILE = Path(__file__).with_name("notes.txt")


def read_text(path):
    """Return the whole text of the file at path."""
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Sorry, the file '{path.name}' was not found.")
        return None


def clean_words(text):
    """Return a list of lowercase words with PUNCTUATION stripped from both ends."""
    cleaned = []
    for piece in text.split():
        word = piece.lower().strip(PUNCTUATION)
        if word:
            cleaned.append(word)
    return cleaned


def top_words(words, how_many=5):
    """Return (word, count) pairs, most common first."""
    return Counter(words).most_common(how_many)


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FILE
    print(f"Word report for {path.name}")
    text = read_text(path)
    if text is None:
        return
    if not text:
        print("The file is empty.")
        return
    lines = text.splitlines()
    raw_words = text.split()
    cleaned = clean_words(text)
    print(f"Lines: {len(lines)}")
    print(f"Words: {len(raw_words)}")
    print("Top 5 words:")
    for word, count in top_words(cleaned, 5):
        print(f"  {word}: {count}")


if __name__ == "__main__":
    main()