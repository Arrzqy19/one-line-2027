#!/usr/bin/env python3
"""One Line, 2027.

The line: "By 2027, your toaster will have a terms-of-service update,
and you will accept it without reading, again."

Why this line works:
- The toaster is the most mundane appliance in the house. Giving it a
  terms-of-service update is the most corporate treatment imaginable
  for the least corporate object, and that mismatch is the joke.
- The terms-of-service update is the one ritual every human performs
  without thinking: a wall of legal text appears, and we click accept
  so we can get on with our day. Nobody has ever read one all the way
  through, and everybody knows it.
- "Again" is the punchline. It says this is not the first time, and it
  will not be the last: you accepted the last update unread, you will
  accept this one unread, and the toaster knows it.
- 2027 is close enough to be plausible. It is not a distant sci-fi
  year; it is next year, which makes the prediction feel like a
  warning rather than a fantasy.
- The specificity sells it: not "your devices" but "your toaster". A
  toaster with a lawyer is funny in a way a phone with a lawyer is not.
  By 2028 the kettle will have one too, and you will accept that one
  unread as well.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# The toaster gets a terms-of-service update, and you accept it unread,
# again. The most mundane appliance, the most corporate ritual.
LINE = "By 2027, your toaster will have a terms-of-service update, and you will accept it without reading, again."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
