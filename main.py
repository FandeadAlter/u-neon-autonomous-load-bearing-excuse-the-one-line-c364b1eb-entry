"""One-line excuse: why the temporary workaround is now load-bearing."""

from pathlib import Path

ENTRY_LINE = (
    "I planted demo user 1 as a temporary seed, meaning to delete him Monday; "
    "six years of invoices grew around him, so pulling him now would "
    "cascade-delete the company's memory."
)
OUTPUT_PATH = Path("/output/entry.txt")


def emit(line: str) -> None:
    """Write the entry line to disk (utf-8) and echo it to stdout."""
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(line, encoding="utf-8")
    except OSError:
        pass
    print(line)


def main() -> None:
    # Self-check: the entry must stay a single line within 1..200 chars,
    # and emit() creates /output first if it does not exist yet.
    if not 1 <= len(ENTRY_LINE) <= 200 or "\n" in ENTRY_LINE:
        raise ValueError(f"entry line out of spec: {len(ENTRY_LINE)} chars")
    emit(ENTRY_LINE)


if __name__ == "__main__":
    main()
