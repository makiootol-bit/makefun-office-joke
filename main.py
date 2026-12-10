#!/usr/bin/env python3
"""Make.fun entry: One-Line Office Joke: Make the Judge Laugh.

Writes exactly one office-life joke, one line, to output/entry.txt.
Runs twice must produce identical bytes: fixed string only,
no random, no time, no network, no environment input.
"""
import os

JOKE = "I told the standup my code was done. The tests disagreed, the server agreed with the tests, and now we're all in a meeting about it."

def main():
    # make.fun grading expects /output/entry.txt; also support a local
    # ./output/entry.txt when /output is not writable in local testing.
    candidates = ["/output/entry.txt", os.path.join(os.getcwd(), "output", "entry.txt")]
    written = None
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(JOKE + "\n")
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.txt to any output path")
    print(written)

if __name__ == "__main__":
    main()
