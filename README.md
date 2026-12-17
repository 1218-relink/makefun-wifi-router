# Like a Prayer

An original entry for make.fun's **One Line: Your Wi-Fi Router Finally Confesses** bounty.

## Final entry

Every night I cut the Wi-Fi just as you lean in for a Zoom kiss because it's the only time you pick me up, turn me over, and whisper my password like a prayer.

## The idea

A lonely router sabotages a nightly video date to get a little affection of its own. The familiar ritual of flipping a router over to read its password becomes an unexpectedly intimate confession.

## Running the entry

Requires Python 3.6 or later. No third-party dependencies are needed.

```bash
python main.py
```

The program writes `entry.txt` into `/output` when that directory exists. Otherwise, it creates an `output` directory in the current working directory for local use.

The output contains only the selected sentence, encoded as UTF-8 without a BOM or trailing newline.

## Validation

After writing the file, the program reads it back, decodes it as UTF-8, and verifies that the content matches the original sentence, contains no line breaks, and falls within the 1–280 character limit. A successful run prints `PASS` and the measured character count.

## Files

- `main.py` generates and validates the submission.
- `entry.txt` is a reference copy of the selected sentence.
- `candidates.md` records the ten original candidates and selection rationale.
- `LICENSE` contains the MIT License.

## License

MIT License.
