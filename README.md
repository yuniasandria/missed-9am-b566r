# Missed 9 AM Call Excuse

A tiny standard-library Python program that writes a one-line excuse for
missing a 9 AM call.

Run it with `python3 main.py`. It writes the line to `entry.txt` inside
`$ENTRY_OUT` when that variable names a directory, to the file named by
`$ENTRY_OUT` otherwise, and to `/output/entry.txt` when `ENTRY_OUT` is unset.
