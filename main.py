from pathlib import Path

ENTRY = "Every night I cut the Wi-Fi just as you lean in for a Zoom kiss because it's the only time you pick me up, turn me over, and whisper my password like a prayer."


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"Expected 1 to 280 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must fit on one line")

    output = Path("/output")
    if not output.is_dir():
        output = Path.cwd() / "output"
        output.mkdir(exist_ok=True)

    destination = output / "entry.txt"
    destination.write_text(ENTRY, encoding="utf-8")
    if destination.read_bytes().decode("utf-8") != ENTRY:
        raise ValueError("Saved text differs from the original entry")
    print(f"PASS: {destination} ({len(ENTRY)} characters, UTF-8)")


if __name__ == "__main__":
    main()
