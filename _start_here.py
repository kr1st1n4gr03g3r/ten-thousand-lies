# start.py
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
LYRICS_PATH = ROOT / "lyrics.txt"
MAIN_SCRIPT = ROOT / "scripts" / "_still_cannot_fix_this_broken_machine.py"


def main() -> int:
    if not LYRICS_PATH.exists():
        LYRICS_PATH.write_text("", encoding="utf-8")
        print("Created lyrics.txt (empty).")

    print("1) Please paste your song lyrics into lyrics.txt and save.")
    input("Press Enter when done...")

    if not LYRICS_PATH.exists():
        print("lyrics.txt is missing.")
        return 1

    run_choice = input("2) Run script now? (Y/N) ").strip().lower()
    if run_choice not in {"y", "yes"}:
        print("Ok, not running.")
        return 0

    if not MAIN_SCRIPT.exists():
        print(f"Missing main script: {MAIN_SCRIPT}")
        return 1

    print("3) Running main script...\n")
    result = subprocess.run(
        [sys.executable, str(MAIN_SCRIPT)],
        cwd=str(ROOT),
    )
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())