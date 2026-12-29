#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/11"""

from pathlib import Path
from typing import NamedTuple


EXAMPLE = """
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""


# Run the program for a given initial acc value and print the result
# Instructions follow this format:
# acc = [value|acc] [+-] [value|acc] [if acc <|> value]


class Command(NamedTuple):
    """Set acc to sign * acc + amount, if acc passes the comparison."""
    sign: int       # 1 for acc + amount, -1 for amount - acc
    amount: int
    compare: str    # "<", ">", or "" for always
    limit: int


def parse(text):
    return text.strip().splitlines()


def read_file(fname):
    return Path(fname).read_text()


def parse_instruction(instruction):
    """Parse an instruction into a Command."""
    words = instruction.split()
    match words[2:]:
        case ["acc", "+", amount, *condition]:
            sign = 1
        case [amount, "-", "acc", *condition]:
            sign = -1
    match condition:
        case ["if", "acc", compare, limit]:
            return Command(sign, int(amount), compare, int(limit))
        case []:
            return Command(sign, int(amount), "", 0)


def run_command(acc, command):
    """Apply the command to acc and return the result."""
    if command.compare == "<" and not acc < command.limit:
        return acc
    if command.compare == ">" and not acc > command.limit:
        return acc
    return command.sign * acc + command.amount


def run_program(initial_acc, instructions):
    acc = initial_acc
    for instruction in instructions:
        acc = run_command(acc, parse_instruction(instruction))
    return acc


def check_example_part1():
    assert run_program(2026, parse(EXAMPLE)) == 3545


def run_part1():
    print("Part 1:", run_program(2026, parse(read_file("day11.txt"))))


def main():
    check_example_part1()
    run_part1()


if __name__ == "__main__":
    main()
