"""Copy the one-line entry in entry.txt to /output/entry.txt.

The scored text lives in entry.txt next to this file. This script
only moves those exact bytes to the path the judge reads, adding
nothing and changing nothing.
"""

from pathlib import Path


def load_text() -> str:
    source = Path(__file__).resolve().parent / "entry.txt"
    return source.read_text(encoding="utf-8")


def emit() -> None:
    payload = load_text()
    if not payload.strip():
        raise SystemExit("entry.txt is empty, nothing to emit")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(payload, encoding="utf-8")
    print(f"entry copied: {len(payload)} chars -> {target}")


if __name__ == "__main__":
    emit()
