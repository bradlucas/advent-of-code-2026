#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/3"""

from itertools import combinations
from pathlib import Path


CELL_VALUES = {"#": 1, ".": 0}


def parse(text):
    """Convert a grid of # and . into rows of 1s and 0s."""
    return [
        [CELL_VALUES[char] for char in line.strip()]
        for line in text.splitlines()
        if line.strip()
    ]


def read_file(fname):
    return parse(Path(fname).read_text())


def find_points(matrix):
    """Return the (row, col) of every 1 in the matrix"""
    return {
        (r, c)
        for r, row in enumerate(matrix)
        for c, value in enumerate(row)
        if value
    }


def count_squares(matrix):
    """Count the squares that have a 1 at all four corners

    Two #s in a row can be a top edge of a square. The gap
    between them is the side length, which tells you where the bottom
    corners must be.
    """
    points = find_points(matrix)
    count = 0
    for r, row in enumerate(matrix):
        cols = [c for c, value in enumerate(row) if value]
        for left, right in combinations(cols, 2):
            side = right - left
            if (r + side, left) in points and (r + side, right) in points:
                count += 1
    return count

def count_all_squares(matrix):
    points = find_points(matrix)
    count = 0
    for r1, c1 in points:
        for r2, c2 in points:
            dr, dc = r2 - r1, c2 - c1
            # Only use edges going right or down-right, so each square counts once
            if dr >= 0 and dc > 0:
                if (r2 + dc, c2 - dr) in points and (r1 + dc, c1 - dr) in points:
                    count += 1
    return count

def check_examples_part1():
    # one large square
    assert count_squares(parse("""
        #...#
        .....
        .....
        .....
        #...#
    """)) == 1

    assert count_squares(parse("""
        .#..#
        .....
        .....
        .#..#
        .....
    """)) == 1

    assert count_squares(parse("""
        .....
        .....
        .##..
        .##..
        .....
    """)) == 1

    assert count_squares(parse("""
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
    """)) == 1

    # 2 squares
    assert count_squares(parse("""
        #..#
        .##.
        .##.
        #..#
    """)) == 2

    assert count_squares(parse("""
        #...#
        .....
        ..#.#
        .....
        #.#.#
    """)) == 2

    assert count_squares(parse("""
        #...#..
        .......
        ..#...#
        .......
        #...#..
        .......
        ..#...#
    """)) == 2

    assert count_squares(parse("""
        .##..
        .##.#
        .....
        #.##.
        ..##.
    """)) == 2

    # 5 squares
    assert count_squares(parse("""
        #.#.#
        .....
        #.#.#
        .....
        #.#.#
    """)) == 5

    # 30 squares
    assert count_squares(parse("""
        #####
        #####
        #####
        #####
        #####
    """)) == 30


def check_examples_part2():
    # 1 square
    assert count_all_squares(parse("""
        #...#
        .....
        .....
        .....
        #...#
    """)) == 1

    assert count_all_squares(parse("""
        .#...
        ....#
        .....
        #....
        ...#.
    """)) == 1

    assert count_all_squares(parse("""
        ..#..
        .....
        #...#
        .....
        ..#..
    """)) == 1

    assert count_all_squares(parse("""
        ....#..
        .......
        #......
        .......
        ......#
        .......
        ..#....
    """)) == 1

    # 6 squares
    assert count_all_squares(parse("""
        #..#..#
        .......
        .......
        #..#..#
        .......
        .......
        #..#..#
    """)) == 6

    assert count_all_squares(parse("""
        ..#....
        ....#..
        .#....#
        ...#...
        #....#.
        ..#....
        ....#..
    """)) == 6

    # 5 squares
    assert count_all_squares(parse("""
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
    """)) == 5

    # 196 squares
    assert count_all_squares(parse("""
        #######
        #######
        #######
        #######
        #######
        #######
        #######
    """)) == 196

def main():
    check_examples_part1()
    matrix = read_file("day03.txt")
    print(count_squares(matrix))

    check_examples_part2()
    print(count_all_squares(matrix))

if __name__ == "__main__":
    main()
