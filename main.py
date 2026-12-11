from pathlib import Path

LINE = (
    "Shipped the fix in 6 minutes; blocked since 9:03 by a human's "
    "'quick question,' now on reply 47, a spreadsheet, and a follow-up meeting."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
