#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/7"""

from fractions import Fraction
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

# M and B depend on each other, so build_map can't locate them.
EXAMPLE2 = """
A is at 0,0
M is between A and B
B is +10,+0 from M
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


def to_equation(instruction):
    """Return the instruction as amounts of each node that add up to zero."""
    name, _, *words = instruction.split()
    match words:
        case ["at", pair]:
            x, y = parse_pair(pair)
            return {name: 1, "x": -x, "y": -y}
        case ["between", a, "and", b]:
            return {name: 2, a: -1, b: -1}
        case [offset, "from", other]:
            dx, dy = parse_pair(offset)
            return {name: 1, other: -1, "x": -dx, "y": -dy}


def subtract(equation, other, times):
    """Return equation minus other multiplied by times."""
    result = dict(equation)
    for key, amount in other.items():
        result[key] = result.get(key, 0) - times * amount
    return {key: amount for key, amount in result.items() if amount}


def solve(instructions):
    """Return a dict of every node that can be located to its position."""
    solved = {}
    for equation in map(to_equation, instructions):
        # Replace the nodes we already have an equation for
        for node in [key for key in equation if key in solved]:
            equation = subtract(equation, solved[node], equation[node])

        # Solve for any node that is left
        node = next((key for key in equation if key not in ("x", "y")), None)
        if node is None:
            continue    # this instruction told us nothing new
        equation = {k: Fraction(v) / equation[node] for k, v in equation.items()}

        # Use it to simplify the earlier equations
        for other, row in solved.items():
            if node in row:
                solved[other] = subtract(row, equation, row[node])
        solved[node] = equation

    # A node is located if its equation mentions no other nodes
    return {
        node: (int(-row.get("x", 0)), int(-row.get("y", 0)))
        for node, row in solved.items()
        if row.keys() <= {node, "x", "y"}
    }


def check_example_part2():
    assert solve(parse(EXAMPLE2))["M"] == (10, 0)


def run_part2():
    x, y = solve(read_file("day07.txt"))["X"]
    print(f"Part 2: {x},{y}")


def main():
    check_example_part1()
    run_part1()
    check_example_part2()
    run_part2()


if __name__ == "__main__":
    main()
