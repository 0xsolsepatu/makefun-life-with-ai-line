import os
from pathlib import Path

LINE = (
    "My AI assistant gets 'please', 'thank you' and full sentences; "
    "my husband gets 'bins' and a point at the door."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
