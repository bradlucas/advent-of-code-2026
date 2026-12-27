#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/4"""

from itertools import cycle
from pathlib import Path


def read_file(fname):
    return Path(fname).read_text().strip().splitlines()


def try_length(barcode, length):
    """Return a command of this length that prints barcode, or None."""
    command = ["?"] * length
    for i, color in enumerate(barcode):
        if color == "?":
            continue
        slot = i % length
        if command[slot] not in ("?", color):
            return None    # this slot already needs a different color
        command[slot] = color
    return "".join(command).replace("?", "r")    # any color will do


def printer_command(barcode):
    """Return a shortest command that prints barcode when repeated."""
    for length in range(1, len(barcode) + 1):
        command = try_length(barcode, length)
        if command:
            return command


def prints(command, barcode):
    """Check that repeating command matches barcode."""
    return all(b in ("?", c) for b, c in zip(barcode, cycle(command)))


def check_example(barcode, expected):
    """Check the length and output, since free slots can be any color."""
    command = printer_command(barcode)
    assert len(command) == len(expected)
    assert prints(command, barcode)


def check_examples_part1():
    check_example("rgbrgbrgbr", "rgb")
    check_example("?rv", "vr")
    check_example("o??v???y", "ovyvo")
    check_example("??bg?v??", "bvbg")
    check_example("??b?????", "b")
    check_example("???", "r")


def main():
    check_examples_part1()
    barcodes = read_file("day04.txt")
    cnt = sum(len(printer_command(barcode)) for barcode in barcodes)
    print("Part 1:", cnt)

    # For Part 2 create a single barcode from the entire file
    big_barcode = "".join(barcodes)
    print("Part 2:", len(printer_command(big_barcode)))


if __name__ == "__main__":
    main()
