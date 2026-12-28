#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/8"""

from math import isqrt
from pathlib import Path


EXAMPLE = """
Seed: abcde
Password start: 60
Password length: 8
"""

PART2_EXTRA = 100_000_000_000_000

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


def check_example_part1():
    assert find_password(parse(EXAMPLE)) == "dceacbed"


def run_part1():
    print("Part 1:", find_password(read_file("day08.txt")))


def letter_at(position, seed):
    """Return the letter at this position of the extended seed, counting from 0."""
    while position >= len(seed):
        added = position - len(seed)
        # The last step that begins at or before this letter
        step = (isqrt(8 * added + 1) - 1) // 2
        offset = added - step * (step + 1) // 2
        position = 2 * step - offset    # where this letter was copied from
    return seed[position]


def find_far_password(settings, extra):
    """Return the password when extra is added to its start."""
    seed = settings["Seed"]
    start = int(settings["Password start"]) + extra - 1    # count from 0
    length = int(settings["Password length"])
    return "".join(letter_at(p, seed) for p in range(start, start + length))


def check_example_part2():
    assert find_far_password(parse(EXAMPLE), PART2_EXTRA) == "edebcaac"


def run_part2():
    settings = read_file("day08.txt")
    print("Part 2:", find_far_password(settings, PART2_EXTRA))


def main():
    check_example_part1()
    run_part1()
    check_example_part2()
    run_part2()


if __name__ == "__main__":
    main()
