#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/6"""

from collections import defaultdict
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
        # parse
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


def main():
    check_example_part1()
    print("Part 1:", find_center(build_map(read_file("day06.txt"))))


if __name__ == "__main__":
    main()
