"""Funniest 3 AM Trading Bot Status Line entry.

Writes one short overnight status ping to /output/entry.txt, exactly as
the make.fun program/v1 harness expects. Deterministic: the same line
on every run, no network, no randomness, no secrets.
"""

from pathlib import Path

LINE = (
    "03:00 status: bought the dip, met its whole family of lower dips, "
    "and now we're holding hands at -7%. No action needed. Sleep."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        # Local run outside the grader sandbox: fall back beside the cwd
        # so `python3 main.py` still proves the entry end to end.
        Path("entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
