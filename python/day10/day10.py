#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/10"""

from math import prod
from pathlib import Path
from typing import NamedTuple


# Each region is a maze of paths (.) and crystals (#). Every robot (@) has to
# reach a shelter (S). Add up the fewest steps in each region, then multiply
# the totals.


EXAMPLE1 = """
###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################
"""

EXAMPLE2 = """
#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################
"""

EXAMPLE3 = """
#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################
"""


class Region(NamedTuple):
    open_tiles: set    # every (x, y) a robot can stand on
    robots: list       # where each robot starts
    shelters: set


def build_board(text):
    """Parse region text into a board."""
    cells = {
        (x, y): cell
        for y, line in enumerate(text.strip().splitlines())
        for x, cell in enumerate(line)
    }
    return Region(
        open_tiles={position for position, cell in cells.items() if cell != "#"},
        robots=[position for position, cell in cells.items() if cell == "@"],
        shelters={position for position, cell in cells.items() if cell == "S"},
    )


def parse_regions(text_blocks):
    return [build_board(text) for text in text_blocks]


def read_file(fname):
    """Return blocks of text after reading file and splitting on blank lines"""
    return Path(fname).read_text().strip().split("\n\n")


def get_neighbors(position, open_tiles):
    """Return the open tiles next to a position."""
    x, y = position
    return {(x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)} & open_tiles


def steps_to_shelter(robot, region):
    """Return the fewest steps from robot to a shelter."""
    seen = {robot}
    new = {robot}
    steps = 0
    while not new & region.shelters:
        steps += 1
        new = {n for tile in new for n in get_neighbors(tile, region.open_tiles)} - seen
        seen |= new
    return steps


def calc_robot_paths(region):
    """Return the number of instructions each robot needs to reach a shelter."""
    return [steps_to_shelter(robot, region) for robot in region.robots]


def check_example_part1():
    assert sum(calc_robot_paths(build_board(EXAMPLE1))) == 28
    assert sum(calc_robot_paths(build_board(EXAMPLE2))) == 36
    assert sum(calc_robot_paths(build_board(EXAMPLE3))) == 48


def run_part1():
    regions = parse_regions(read_file("day10.txt"))
    print("Part 1:", prod(sum(calc_robot_paths(region)) for region in regions))


def main():
    check_example_part1()
    run_part1()


if __name__ == "__main__":
    main()
