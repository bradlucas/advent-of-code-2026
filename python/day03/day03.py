#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/3"""


def read_file(fname):
    CELL_VALUES = {"#": 1, ".": 0}
    with open(fname) as f:
                return [
            [CELL_VALUES[char] for char in line.strip()]
            for line in f if line.strip()
        ]


def main():
    print(read_file("day03-test.txt"))


if __name__ == "__main__":
    main()
