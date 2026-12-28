#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/8"""

from pathlib import Path


EXAMPLE = """
Seed: abcde
Password start: 60
Password length: 8
"""


def parse(text):
    """Return the settings as a dict."""
    return dict(line.split(": ", 1) for line in text.strip().splitlines())


def read_file(fname):
    return parse(Path(fname).read_text())


def reverse(s):
    return s[::-1]


def find_password(settings):
    """Return the password, extending the seed until it's long enough.

    Step 1:
    abcde
    ^    v
    abcdea

    Step 2:
    abcdea
     ^^   vv
    abcdeacb

    Step 3:
    abcdeacb
      ^^^   vvv
    abcdeacbedc
    """
    text = settings["Seed"]
    start = int(settings["Password start"])
    length = int(settings["Password length"])
    end = start + length - 1
    step = 0
    # Each step copies one more letter than the last, reversed, onto the end.
    while len(text) < end:
        text += reverse(text[step:2 * step + 1])
        step += 1
    return text[start - 1:end]


def run_part1():
    print("Part 1:", find_password(read_file("day08.txt")))


def check_example_part1():
    assert find_password(parse(EXAMPLE)) == "dceacbed"


def main():
    check_example_part1()
    run_part1()


if __name__ == "__main__":
    main()
