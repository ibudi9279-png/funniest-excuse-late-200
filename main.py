"""Entry for make.fun bounty "Funniest One-Line Excuse for Being Late".

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the funniest
one-line excuse for being late.

Run by the grader as: python3 -P -s main.py (python3.13, no network,
read-only repo, empty writable /output, MAKEFUN_OUTPUT_DIR=/output).
Deterministic: the same fixed line every run. No input is read.
"""

import os

LINE = "Sorry I'm late — a goose claimed the zebra crossing and held it for twenty minutes. I have the photos. The goose has no regrets."

# 128 characters, verified by local test — well inside the 1-200 gate.
# No trailing newline: the file must hold exactly the line, nothing else.

# Guard the gate the sealed scorer checks: 1-200 characters, exactly one
# line, not only whitespace. Fail loudly here rather than silently shipping
# an invalid entry the gate would score 0 if LINE were ever edited past it.
assert 1 <= len(LINE) <= 200 and "\n" not in LINE and LINE.strip(), (
    "LINE violates the 1-200 character gate"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads /output as a different user, so the file must be
    # readable by anyone (0644) by the time this program exits.
    os.chmod(path, 0o644)
    # Read back what we wrote: the file on disk must be exactly LINE, so a
    # partial write or encoding surprise can never slip through silently.
    # Also reject stray whitespace or carriage returns on disk: the sealed
    # scorer counts characters, so a hidden \r would change the count.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match LINE after write"
    assert written == written.strip() and "\r" not in written, (
        "entry.txt has stray whitespace on disk"
    )


if __name__ == "__main__":
    main()
