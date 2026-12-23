from pathlib import Path

ENTRY = "I'm at 3% and you're still scrolling like I'm plugged into the wall of destiny."


def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
