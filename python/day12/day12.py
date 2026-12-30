#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/12"""

from heapq import heappop, heappush
from pathlib import Path


EXAMPLE = """
Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""


# Leaving by each side: how x and y change, and the side you arrive at
OUT = {"L": (-1, 0, "R"), "R": (1, 0, "L"), "U": (0, -1, "D"), "D": (0, 1, "U")}

# Steps between the sides of a single tile: none for an opening, no way through a wall
TILES = {
    "#": {side: {} for side in OUT},
    ".": {side: dict.fromkeys(OUT, 0) for side in OUT},
}


def parse(text):
    """Return a dict of each room's name to its (recursive, mundane) blocks."""
    rooms = {}
    for part in text.split("Room ")[1:]:
        name, *rows = part.split()
        half = len(rows) // 2
        rooms[name[1]] = (rows[:half], rows[half:])    # name is '"T":'
    return rooms


def read_file(fname):
    return Path(fname).read_text()


def steps_from(block, crossings, side):
    """Return the fewest steps from one side of the block to each side it connects to."""
    middle, last = len(block) // 2, len(block) - 1
    doors = {
        "L": (0, middle, "L"),
        "R": (last, middle, "R"),
        "U": (middle, 0, "U"),
        "D": (middle, last, "D"),
    }
    fewest = {doors[side]: 0}
    queue = [(0, doors[side])]
    while queue:
        steps, place = heappop(queue)
        if steps > fewest[place]:
            continue    # we've since found a quicker way here
        x, y, at = place
        # Cross this cell to another side...
        options = [(steps + cost, (x, y, to)) for to, cost in crossings[block[y][x]][at].items()]
        # ...or step into the next cell
        dx, dy, arrive = OUT[at]
        if 0 <= x + dx <= last and 0 <= y + dy <= last:
            options.append((steps + 1, (x + dx, y + dy, arrive)))
        for total, there in options:
            if total < fewest.get(there, total + 1):
                fewest[there] = total
                heappush(queue, (total, there))
    return {to: fewest[door] for to, door in doors.items() if to != side and door in fewest}


def measure(blocks, crossings):
    """Return the steps between the sides of every block."""
    return {
        name: {side: steps_from(block, crossings, side) for side in OUT}
        for name, block in blocks.items()
    }


def find_fewest_steps(rooms, expansions):
    """Return the fewest steps from left to right across the expanded room T.

    The full grid is far too big to build. All that matters about a room is
    the number of steps between its sides, so work that out for the small
    rooms and use it to measure the next size up, once per expansion.
    """
    mundane = {name: block for name, (_, block) in rooms.items()}
    recursive = {name: block for name, (block, _) in rooms.items()}
    crossings = measure(mundane, TILES)
    for _ in range(expansions + 1):    # room T itself, then each expansion
        crossings = measure(recursive, crossings)
    return crossings["T"]["L"]["R"]


def check_example_part1():
    assert find_fewest_steps(parse(EXAMPLE), 8) == 19472200


def run_part1():
    print("Part 1:", find_fewest_steps(parse(read_file("day12.txt")), 8))


def main():
    check_example_part1()
    run_part1()


if __name__ == "__main__":
    main()
