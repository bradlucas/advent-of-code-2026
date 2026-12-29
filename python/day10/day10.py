#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/10"""

from collections import defaultdict
from heapq import heappop, heappush
from itertools import combinations, product
from math import prod
from pathlib import Path
from typing import NamedTuple


# Each region is a maze of paths (.) and crystals (#). Every robot (@) has to
# reach a shelter (S). Add up the fewest steps in each region, then multiply the totals.
# In part 2 every robot obeys the same instructions together, and all must be on shelters at once.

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

DIRECTIONS = [(0, -1), (0, 1), (-1, 0), (1, 0)]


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


def check_examples_part1():
    assert sum(calc_robot_paths(build_board(EXAMPLE1))) == 28
    assert sum(calc_robot_paths(build_board(EXAMPLE2))) == 36
    assert sum(calc_robot_paths(build_board(EXAMPLE3))) == 48


def run_part1():
    regions = parse_regions(read_file("day10.txt"))
    print("Part 1:", prod(sum(calc_robot_paths(region)) for region in regions))


def move_all(robots, direction, open_tiles):
    """Return the robots' positions after one instruction. Blocked robots stay put."""
    dx, dy = direction
    moved = []
    for x, y in robots:
        target = (x + dx, y + dy)
        moved.append(target if target in open_tiles else (x, y))
    return tuple(moved)


def steps_together(region):
    """Return the fewest instructions that put every robot on a shelter at once."""
    start = tuple(region.robots)
    seen = {start}
    new = {start}
    steps = 0
    while not any(region.shelters.issuperset(robots) for robots in new):
        steps += 1
        new = {move_all(robots, d, region.open_tiles) for robots in new for d in DIRECTIONS} - seen
        seen |= new
    return steps


# 1. where can each robot go?
def reachable(robot, region):
    """Return every tile the robot could ever stand on."""
    seen = {robot}
    new = {robot}
    while new:
        new = {n for tile in new for n in get_neighbors(tile, region.open_tiles)} - seen
        seen |= new
    return seen


# 2. the steps each pair needs
# This spreads backward from "both on shelters"
def pair_table(area_a, area_b, region):
    """Return the steps two robots need from every arrangement of the pair."""
    came_from = defaultdict(set)
    for pair in product(area_a, area_b):
        for direction in DIRECTIONS:
            came_from[move_all(pair, direction, region.open_tiles)].add(pair)

    new = {pair for pair in product(area_a, area_b) if region.shelters.issuperset(pair)}
    table = dict.fromkeys(new, 0)
    steps = 0
    while new:
        steps += 1
        new = {before for pair in new for before in came_from[pair]} - table.keys()
        table.update(dict.fromkeys(new, steps))
    return table


def shelter_distances(region):
    """Return the steps from every tile to the shelter it can reach."""
    distances = dict.fromkeys(region.shelters, 0)
    new = set(region.shelters)
    steps = 0
    while new:
        steps += 1
        new = {n for tile in new for n in get_neighbors(tile, region.open_tiles)} - distances.keys()
        distances.update(dict.fromkeys(new, steps))
    return distances


def estimate_alone(region):
    """Estimate using the robot that is farthest from its shelter."""
    distances = shelter_distances(region)
    return lambda robots: max(distances[robot] for robot in robots)


def estimate_pairs(region):
    """Estimate using the pair of robots that needs the most steps."""
    areas = [reachable(robot, region) for robot in region.robots]
    tables = {
        (a, b): pair_table(areas[a], areas[b], region)
        for a, b in combinations(range(len(areas)), 2)
    }
    return lambda robots: max(table[robots[a], robots[b]] for (a, b), table in tables.items())


# 3. guided search
def steps_guided(region):
    """Return the same answer as steps_together, trying promising arrangements first."""
    # With only two robots, a pair table would be the whole puzzle
    at_least = estimate_alone(region) if len(region.robots) == 2 else estimate_pairs(region)
    start = tuple(region.robots)
    fewest = {start: 0}
    queue = [(at_least(start), start)]
    while queue:
        _, robots = heappop(queue)
        if region.shelters.issuperset(robots):
            return fewest[robots]
        steps = fewest[robots] + 1
        for direction in DIRECTIONS:
            moved = move_all(robots, direction, region.open_tiles)
            if steps < fewest.get(moved, steps + 1):
                fewest[moved] = steps
                heappush(queue, (steps + at_least(moved), moved))


def check_examples_part2():
    assert steps_together(build_board(EXAMPLE1)) == steps_guided(build_board(EXAMPLE1)) == 21
    assert steps_together(build_board(EXAMPLE2)) == steps_guided(build_board(EXAMPLE2)) == 16
    assert steps_together(build_board(EXAMPLE3)) == steps_guided(build_board(EXAMPLE3)) == 34


def run_part2():
    regions = parse_regions(read_file("day10.txt"))
    print("Part 2:", prod(steps_guided(region) for region in regions))


def main():
    check_examples_part1()
    run_part1()
    check_examples_part2()
    run_part2()


if __name__ == "__main__":
    main()
