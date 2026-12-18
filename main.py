"""Umbrella excuse entry for make.fun.

Writes one funny line, in the umbrella's own voice, to /output/entry.txt.
The line was chosen from eight drafts against a concrete benchmark:
umbrella voice, a specific rain scene, named working-condition details,
and a final HR twist that lands on first read.
"""

import os
import sys


LINE = (
    "I didn't vanish in the rain, I filed a grievance: three broken ribs, "
    "zero sick days, left dripping in a train door again — and HR called "
    "the 40-mph wind my performance review."
)


def check_line(line: str) -> None:
    """Fail loudly if the entry would miss the gate or the brief."""
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry is {len(line)} characters, limit is 280")
    line.encode("utf-8")
    lowered = line.lower()
    for marker in ("rain", "ribs", "train", "wind", "hr"):
        if marker not in lowered:
            raise ValueError(f"entry is missing umbrella detail: {marker}")
    if "i didn't vanish" not in lowered:
        raise ValueError("entry must speak in the umbrella's own voice")
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain a link")


def output_path() -> str:
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    return "/output/entry.txt"


def main() -> int:
    check_line(LINE)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written.rstrip("\n") != LINE:
        raise RuntimeError("written entry does not match the checked line")
    check_line(written.rstrip("\n"))

    print(f"wrote {len(LINE)} characters ({len(LINE.encode('utf-8'))} bytes) to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
