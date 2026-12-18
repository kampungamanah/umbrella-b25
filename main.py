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
    """Fail loudly if the entry would miss the gate or the brief.

    Form guards run before content checks so a malformed entry reports
    the exact form problem instead of a misleading content error.
    """
    if not isinstance(line, str):
        raise TypeError(f"entry must be str, got {type(line).__name__}")
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line: no newline characters")
    if "\t" in line:
        raise ValueError("entry must not contain tab characters")
    for index, char in enumerate(line):
        code = ord(char)
        # Reject C0/C1 controls and DEL; printable text and the em dash pass.
        if code < 0x20 or 0x7F <= code <= 0x9F:
            raise ValueError(
                f"entry contains control character U+{code:04X} at index {index}"
            )
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry is {len(line)} characters, limit is 280")
    try:
        line.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not encodable as strict UTF-8: {exc}") from exc
    if "  " in line:
        raise ValueError("entry must use single spaces between words")
    lowered = line.lower()
    link_markers = ("http://", "https://", "www.", "://", ".com", ".net", ".org")
    for marker in link_markers:
        if marker in lowered:
            raise ValueError(f"entry must not contain a link or domain: {marker}")
    for marker in ("rain", "ribs", "train", "wind", "hr"):
        if marker not in lowered:
            raise ValueError(f"entry is missing umbrella detail: {marker}")
    if "i didn't vanish" not in lowered:
        raise ValueError("entry must speak in the umbrella's own voice")


def output_path() -> str:
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    return "/output/entry.txt"


def verify_written_bytes(path: str) -> None:
    """Read the file back as raw bytes and verify it byte-for-byte.

    Checks strict UTF-8 decoding, rejects a BOM or CRLF endings, and
    requires exactly one trailing newline after the checked line.
    """
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise RuntimeError("written entry must not start with a UTF-8 BOM")
    if b"\r" in raw:
        raise RuntimeError("written entry must use LF line endings, not CR/CRLF")
    expected = (LINE + "\n").encode("utf-8", errors="strict")
    if raw != expected:
        raise RuntimeError(
            f"written bytes differ from expected: got {len(raw)} bytes, "
            f"expected {len(expected)} bytes"
        )
    try:
        decoded = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise RuntimeError(f"written entry is not strict UTF-8: {exc}") from exc
    if decoded.count("\n") != 1 or not decoded.endswith("\n"):
        raise RuntimeError("written entry must end with exactly one newline")
    body = decoded[:-1]
    if body != LINE:
        raise RuntimeError("written entry does not match the checked line")
    check_line(body)


def main() -> int:
    check_line(LINE)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    verify_written_bytes(path)

    print(f"wrote {len(LINE)} characters ({len(LINE.encode('utf-8'))} bytes) to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
