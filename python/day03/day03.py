#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/3"""


def read_file(fname):
    with open(fname) as f:
        return [
            [1 if char == "#" else 0 for char in line.strip()]
            for line in f if line.strip()
        ]


def main():
    print(read_file("day03-test.txt"))


if __name__ == "__main__":
    main()
