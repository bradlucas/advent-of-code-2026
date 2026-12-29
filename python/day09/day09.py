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
STEPS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}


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


def follow(board, x, y, side):
    """Follow traces to the next damaged tile. Return it and the number of traces."""
    length = 0
    while True:
        dx, dy = STEPS[side]
        x, y = x + dx, y + dy
        if board[x, y] == ".":
            return (x, y), length
        length += 1
        # Leave by the side we didn't come in on
        side = CONNECTS[board[x, y]].replace(OPPOSITE[side], "")


def find_early_loops(board):
    """Return the (x, y, side) of every connection that would close a loop too soon."""
    loop_size = sum(cell != "#" for cell in board.values())
    blocked = set()
    for (x, y), cell in board.items():
        if cell != ".":
            continue
        for side, neighbor in get_neighbors(board, x, y).items():
            if neighbor == "." or OPPOSITE[side] not in CONNECTS[neighbor]:
                continue    # no trace leads away on this side
            end, length = follow(board, x, y, side)
            for other, (dx, dy) in STEPS.items():
                if (x + dx, y + dy) == end and length + 2 < loop_size:
                    blocked.add((x, y, other))
    return blocked


def complete_loop(board):
    """Repair every damaged tile so the traces form one loop. Return the board.

    Fix what the neighbors tell us, then block any connection that would
    close a loop too early, which leaves fewer shapes that fit. Repeat until
    nothing changes.
    """
    fixup_traces(board)
    changed = True
    while changed:
        changed = False
        blocked = find_early_loops(board)
        for (x, y), cell in board.items():
            if cell != ".":
                continue
            neighbors = get_neighbors(board, x, y)
            for side in neighbors:
                if (x, y, side) in blocked:
                    neighbors[side] = "#"
            replacements = get_replacements(neighbors)
            if len(replacements) == 1:
                board[x, y] = replacements[0]
                changed = True
        fixup_traces(board)
    return board


def is_single_loop(board):
    """Return whether one loop passes through every tile that isn't an obstruction."""
    start = next(position for position, cell in board.items() if cell != "#")
    (x, y), side, length = start, CONNECTS[board[start]][0], 0
    while True:
        dx, dy = STEPS[side]
        x, y = x + dx, y + dy
        side = CONNECTS[board[x, y]].replace(OPPOSITE[side], "")
        length += 1
        if (x, y) == start:
            return length == sum(cell != "#" for cell in board.values())


def run_part2():
    board = complete_loop(read_file("day09.txt"))
    assert is_single_loop(board)
    print("Part 2:", calc_print_time(board))


def main():
    check_example_part1()
    check_fixup()
    run_part1()
    run_part2()


if __name__ == "__main__":
    main()
