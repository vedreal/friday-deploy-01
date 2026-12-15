#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt (stdlib only)."""
import os

LINE = (
    "My therapist says I fear commitment, so naturally I deployed Friday "
    "and now spend every weekend with production."
)


def _write(out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    try:
        _write("/output")
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        _write(os.path.join(os.getcwd(), "output"))
    print(LINE)


if __name__ == "__main__":
    main()
