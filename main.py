"""One-line excuse: why the temporary workaround is now load-bearing."""

from pathlib import Path

LINE = (
    "I planted demo user 1 as a temporary seed, meaning to delete him Monday; "
    "six years of invoices grew around him, so pulling him now would "
    "cascade-delete the company's memory."
)


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE, encoding="utf-8")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
