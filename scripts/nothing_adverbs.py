# nothing_adverbs.py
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

    adverbs = {
        t.lemma_.lower()
        for t in doc
        if t.pos_ == "ADV" and t.is_alpha
    }

    print("ADVERBS")
    for word in sorted(adverbs):
        print(word)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())