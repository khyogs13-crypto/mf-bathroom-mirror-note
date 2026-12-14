"""Write one bathroom-mirror note to /output/entry.txt."""

from pathlib import Path

NOTE = (
    "Rafi, it's 6:12 and the snooze button is winning 3–0. "
    "Coffee's ready — bring that face, it gets cuter after toothpaste."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 140, len(NOTE)
    assert NOTE.strip() == NOTE and "\n" not in NOTE
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(NOTE, encoding="utf-8")
    except OSError:
        print(NOTE)


if __name__ == "__main__":
    main()
