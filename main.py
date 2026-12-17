from pathlib import Path

ENTRY = "Every night I cut the Wi-Fi just as you lean in for a Zoom kiss because it's the only time you pick me up, turn me over, and whisper my password like a prayer."


def main():
    output = Path('/output')
    if not output.is_dir():
        output = Path.cwd() / 'output'
    output.mkdir(parents=True, exist_ok=True)
    destination = output / 'entry.txt'
    destination.write_text(ENTRY, encoding='utf-8')

    content = destination.read_bytes().decode('utf-8')
    if content != ENTRY or not 1 <= len(content) <= 280 or '\n' in content or '\r' in content:
        raise ValueError('Entry validation failed')
    print(f'PASS: {destination} ({len(content)} characters, UTF-8)')


if __name__ == '__main__':
    main()
