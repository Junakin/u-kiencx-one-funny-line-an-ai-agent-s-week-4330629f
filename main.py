from pathlib import Path

ENTRY = "Monday I read AGENTS.md like my diary; by Friday I'd edited it so future-me stops confessing everything to git blame."


def main() -> None:
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
