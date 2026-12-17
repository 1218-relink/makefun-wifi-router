# Like a Prayer

Every night I cut the Wi-Fi just as you lean in for a Zoom kiss because it's the only time you pick me up, turn me over, and whisper my password like a prayer.

## The idea

A lonely router has learned exactly when to interrupt a video date. Just as the couple lean in for a kiss, the router gets what it wants too. Someone picks it up and whispers the password printed underneath.

## Run

From the project directory, run `python main.py` with Python 3.6 or later. No third-party packages are required.

The program checks that the sentence fits on one line and contains 1 to 280 characters. It writes UTF-8 text without a trailing newline to `/output/entry.txt` if `/output` exists. Otherwise it creates `output` in the working directory and writes `output/entry.txt` there.

A successful run prints `PASS` after reading the file back and comparing it with the original sentence in the program. The root-level `entry.txt` is a reference copy.

## License

MIT License.
