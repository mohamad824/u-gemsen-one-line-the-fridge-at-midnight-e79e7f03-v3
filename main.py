from pathlib import Path

LINE = "At midnight I opened the fridge for one grape and found a birthday cake with my name misspelled in blue icing, so now I am quietly eating evidence of a party I was not invited to."
MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")


def main():
    if "\n" in LINE or len(LINE) > MAX_CHARS:
        raise ValueError("entry must be one line within the character limit")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
