#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/6"""

from collections import defaultdict
from itertools import product
from pathlib import Path


# Each line lists a light and the lights it connects to: 5-7,6,2 means
# light 5 connects to 7, 6 and 2. This example unfolds into:
#
#   4--9--2
#   |  |  |
#   1--6--5
#   |  |  |
#   3--8--7
#
# The light in the center is 6.
EXAMPLE = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def parse(text):
    return text.split()


def read_file(fname):
    return parse(Path(fname).read_text())


def build_map(instructions):
    """Return a dict of each light to the set of lights it connects to."""
    neighbors = defaultdict(set)
    for instruction in instructions:
        light, others = instruction.split("-")
        for other in others.split(","):
            neighbors[light].add(other)
            neighbors[other].add(light)
    return neighbors


def distances_from(start, neighbors):
    """Return the number of steps from start to every light."""
    distances = {start: 0}
    new = {start}
    steps = 0
    while new:
        steps += 1
        new = {n for light in new for n in neighbors[light]} - distances.keys()
        for light in new:
            distances[light] = steps
    return distances


def find_center(neighbors):
    """Return the light that is equally far from all four corners."""
    corners = [light for light in neighbors if len(neighbors[light]) == 2]
    all_distances = [distances_from(corner, neighbors) for corner in corners]
    for light in neighbors:
        if len({distances[light] for distances in all_distances}) == 1:
            return light


def check_example_part1():
    assert find_center(build_map(parse(EXAMPLE))) == "6"


def run_part1(neighbors):
    print("Part 1:", find_center(neighbors))


def lay_out(neighbors):
    """Return a dict of each light to its (row, col), with a corner at (0,0)."""
    corners = [light for light in neighbors if len(neighbors[light]) == 2]
    from_a = distances_from(corners[0], neighbors)
    corner_b = min(corners[1:], key=from_a.get)   # a nearest other corner
    from_b = distances_from(corner_b, neighbors)
    side = from_a[corner_b]
    return {
        light: (
            (from_a[light] + from_b[light] - side) // 2,
            (from_a[light] - from_b[light] + side) // 2,
        )
        for light in neighbors
    }


def orient(position, swap, flip_x, flip_y):
    """Rotate or mirror a position."""
    x, y = position
    if swap:
        x, y = y, x
    return x * flip_x, y * flip_y


def find_coordinates(target, known, neighbors):
    """Return target's coordinates, given a dict of known lights."""
    grid = lay_out(neighbors)
    first = next(iter(known))    # any known light will do
    for turn in product((False, True), (1, -1), (1, -1)):
        x, y = orient(grid[first], *turn)
        shift_x, shift_y = known[first][0] - x, known[first][1] - y

        def place(light):
            x, y = orient(grid[light], *turn)
            return x + shift_x, y + shift_y

        if all(place(light) == known[light] for light in known):
            return place(target)


def check_example_part2():
    known = {"1": (11, 20), "2": (10, 22), "3": (12, 20)}
    neighbors = build_map(parse(EXAMPLE))
    assert find_coordinates("7", known, neighbors) == (12, 22)


def run_part2(neighbors):
    known = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    x, y = find_coordinates("2026", known, neighbors)
    print(f"Part 2: {x},{y}")


def main():
    check_example_part1()
    check_example_part2()
    neighbors = build_map(read_file("day06.txt"))
    run_part1(neighbors)
    run_part2(neighbors)


if __name__ == "__main__":
    main()
