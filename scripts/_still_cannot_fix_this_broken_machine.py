# _still_cannot_fix_this_broken_machine.py
import json
import subprocess
from pathlib import Path


SCRIPTS = {
    "nouns": "nothing_nouns.py",
    "verbs": "nothing_verbs.py",
    "adjectives": "nothing_adjectives.py",
    "adverbs": "nothing_adverbs.py",
    "pronouns": "nothing_pronouns.py",
    "determiners": "nothing_determiners.py",
    "prepositions": "nothing_prepositions.py",
    "conjunctions": "nothing_conjunctions.py",
    "interjections": "nothing_interjections.py",
}


def run_script(script_name: str) -> list[str]:
    script_path = Path(script_name)
    if not script_path.exists():
        raise FileNotFoundError(f"Missing script: {script_name}")

    result = subprocess.run(
        ["python", script_name],
        capture_output=True,
        text=True,
        check=False,
    )

    if result.returncode != 0:
        msg = result.stderr.strip() or result.stdout.strip() or "(no output)"
        raise RuntimeError(f"{script_name} failed:\n{msg}")

    lines = [ln.strip() for ln in result.stdout.splitlines() if ln.strip()]

    if not lines:
        return []

    first = lines[0]
    if first.isupper() or first.startswith("#"):
        lines = lines[1:]

    return lines


def build_output() -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for category, script in SCRIPTS.items():
        out[category] = run_script(script)
    return out


def merge_append(existing: dict, incoming: dict[str, list[str]]) -> dict[str, list[str]]:
    merged: dict[str, list[str]] = {}
    keys = set(existing.keys()) | set(incoming.keys())
    for k in keys:
        existing_list = existing.get(k, [])
        incoming_list = incoming.get(k, [])
        merged[k] = sorted(set(existing_list) | set(incoming_list))
    return merged


def prompt_choice() -> str:
    while True:
        choice = input("words.json already exists. append, replace, or new? ").strip().lower()
        if choice in {"append", "replace", "new"}:
            return choice
        print("Please type: append, replace, or new")


def prompt_new_filename(default: str = "words") -> str:
    while True:
        name = input(f"New json filename (without .json) [default: {default}]: ").strip()
        if not name:
            name = default
        if name.endswith(".json"):
            name = name[:-5]
        if name:
            return name


def read_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def main() -> int:
    default_path = Path("words.json")

    incoming = build_output()

    output_path = default_path
    mode = "replace"

    if default_path.exists():
        mode = prompt_choice()
        if mode == "new":
            new_name = prompt_new_filename()
            output_path = Path(f"{new_name}.json")
            while output_path.exists():
                print(f"{output_path} already exists.")
                new_name = prompt_new_filename(default=new_name)
                output_path = Path(f"{new_name}.json")

    if mode == "append" and output_path.exists():
        existing = read_json(output_path)
        final_data = merge_append(existing, incoming)
    else:
        final_data = incoming

    output_path.write_text(
        json.dumps(final_data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())