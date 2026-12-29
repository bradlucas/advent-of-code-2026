#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/9"""

from pathlib import Path


# Print time of each tile in EXAMPLE, multiplied by its position factor:
#
# |  5 | 3003 | 14007 |
# |  4 |      |  4004 |
# | 33 | 3009 | 26039 |
#
# Total = 50104

EXAMPLE = """
F-7
|#|
L-J
"""

SHAPES = "|-F7LJ"
CONNECTS = {"|": "UD", "-": "LR", "F": "DR", "7": "DL", "L": "UR", "J": "UL", "#": ""}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}


def parse(text):
    """Return the board as a dict of (x, y) to the tile."""
    return {
        (x, y): cell
        for y, line in enumerate(text.strip().splitlines())
        for x, cell in enumerate(line)
    }


def read_file(fname):
    return parse(Path(fname).read_text())


def get_neighbors(board, x, y):
    """Return the tile on each side of (x, y)."""
    return {
        "U": board.get((x, y - 1), "#"),
        "D": board.get((x, y + 1), "#"),
        "L": board.get((x - 1, y), "#"),
        "R": board.get((x + 1, y), "#"),
    }


def fits(shape, neighbors):
    """Return whether shape agrees with every undamaged neighbor."""
    for side, neighbor in neighbors.items():
        if neighbor == ".":
            continue  # damaged, so it tells us nothing
        we_connect = side in CONNECTS[shape]
        they_connect = OPPOSITE[side] in CONNECTS[neighbor]
        if we_connect != they_connect:
            return False
    return True


def get_replacements(neighbors):
    """Return every shape that fits between these neighbors."""
    return [shape for shape in SHAPES if fits(shape, neighbors)]


def fixup_traces(board):
    """Replace damaged traces (.) where you can replace it with only a single shape.

    For each (.) calculate all of the possible values which will fit
    Replace (.) if there is only a single possible value

    Return the fixed up board
    """
    changed = True
    while changed:
        changed = False
        for (x, y), cell in board.items():
            if cell != ".":
                continue
            replacements = get_replacements(get_neighbors(board, x, y))
            if len(replacements) == 1:
                board[x, y] = replacements[0]
                changed = True
    return board


def position_factor(x, y):
    """Return the multiplier for a tile: 1, plus 1 per row down and 1000 per column across."""
    return 1 + y + (1000 * x)


def get_print_time(cell):
    match cell:
        case "#" | ".":
            val = 0
        case "|":
            val = 2
        case "-":
            val = 3
        case "F":
            val = 5
        case "7":
            val = 7
        case "L":
            val = 11
        case "J":
            val = 13
    return val


def calc_print_time(board):
    """Return the number of microseconds it will take to print the board.

    Ignore obstructions (#) and damaged traces (.)
    Multiply values by position factor
    """
    total = 0
    for (x, y), cell in board.items():
        total += get_print_time(cell) * position_factor(x, y)
    return total


def check_example_part1():
    assert calc_print_time(parse(EXAMPLE)) == 50104


def check_fixup():
    damaged = EXAMPLE.translate(str.maketrans("F-7|LJ", "......"))
    assert fixup_traces(parse(damaged)) == parse(EXAMPLE)


def run_part1():
    print("Part 1:", calc_print_time(fixup_traces(read_file("day09.txt"))))


def main():
    check_example_part1()
    check_fixup()
    run_part1()


if __name__ == "__main__":
    main()
