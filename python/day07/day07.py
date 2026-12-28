#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/7"""

from pathlib import Path

EXAMPLE = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""


def parse(text):
    return text.strip().splitlines()


def read_file(fname):
    return parse(Path(fname).read_text())


def parse_pair(text):
    """Split paired numbers 10379,13888 into (10379, 13888)"""
    x, y = text.split(",")
    return int(x), int(y)


def get_between(a, b):
    """Return the midpoint of two positions."""
    return (a[0] + b[0]) // 2, (a[1] + b[1]) // 2


def get_from(offset, position):
    """Return the position that is offset from another position."""
    dx, dy = parse_pair(offset)
    x, y = position
    return x + dx, y + dy


# | Node | 0       | 1           | 2   | 3 | Function    |
# |------+---------+-------------+-----+---+-------------+
# | A    | at      | 10606,13707 |     |   | parse_pair  |
# | D    | between | E           | and | B | get_between |
# | G    | +0,-0   | from        | H   |   | get_from    |


def locate(words, positions):
    """Return the position these words describe, or None if it isn't known yet."""
    match words:
        case ["at", pair]:
            return parse_pair(pair)
        case ["between", a, "and", b] if a in positions and b in positions:
            return get_between(positions[a], positions[b])
        case [offset, "from", other] if other in positions:
            return get_from(offset, positions[other])
    return None


def build_map(instructions):
    """Return a dict of each node with its position."""
    positions = {}
    found_new = True
    while found_new:
        found_new = False
        for instruction in instructions:
            name, _, *words = instruction.split()
            if name in positions:
                continue
            position = locate(words, positions)
            if position:
                positions[name] = position
                found_new = True
    return positions


def check_example_part1():
    assert build_map(parse(EXAMPLE))["SHOVEL"] == (10185, 13797)


def run_part1():
    x, y = build_map(read_file("day07.txt"))["SHOVEL"]
    print(f"Part 1: {x},{y}")


def main():
    check_example_part1()
    run_part1()


if __name__ == "__main__":
    main()
