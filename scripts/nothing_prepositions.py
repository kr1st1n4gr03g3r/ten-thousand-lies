# nothing_prepositions.py
from pathlib import Path
import spacy


def main() -> int:
    lyrics_path = Path("lyrics.txt")
    if not lyrics_path.exists():
        print("Missing lyrics.txt (expected in the current folder).")
        return 1

    text = lyrics_path.read_text(encoding="utf-8", errors="ignore")

    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)

    # spaCy uses ADP for "adpositions" (prepositions + some similar words)
    prepositions = {
        t.text.lower()
        for t in doc
        if t.pos_ == "ADP" and t.is_alpha
    }

    print("PREPOSITIONS (ADP)")
    for word in sorted(prepositions):
        print(word)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())