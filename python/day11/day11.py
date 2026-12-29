#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/11"""

from collections import defaultdict
from math import inf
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


def split_range(low, high, command):
    """Return the parts of the range that run and skip the command."""
    if command.compare == "<":
        return (low, min(high, command.limit)), (max(low, command.limit), high)
    if command.compare == ">":
        return (max(low, command.limit + 1), high), (low, min(high, command.limit + 1))
    return (low, high), (0, 0)    # always runs

def move_range(low, high, command):
    """Return the range after running the command on it."""
    if command.sign == 1:
        return low + command.amount, high + command.amount
    return command.amount - high + 1, command.amount - low + 1

def combine(ranges):
    """Merge overlapping ranges, adding their counts."""
    changes = defaultdict(int)
    for low, high, count in ranges:
        changes[low] += count
        changes[high] -= count
    edges = sorted(edge for edge, change in changes.items() if change)
    combined = []
    count = 0
    for low, high in zip(edges, edges[1:]):
        count += changes[low]
        if count:
            combined.append((low, high, count))
    return combined

def count_inputs(target, instructions):
    """Return how many starting values end up as target."""
    ranges = [(-inf, inf, 1)]    # every number, one input each
    for instruction in instructions:
        command = parse_instruction(instruction)
        moved = []
        for low, high, count in ranges:
            runs, skips = split_range(low, high, command)
            if runs[0] < runs[1]:
                moved.append((*move_range(*runs, command), count))
            if skips[0] < skips[1]:
                moved.append((*skips, count))
        ranges = combine(moved)
    return sum(count for low, high, count in ranges if low <= target < high)


def check_example_part2():
    assert count_inputs(2026, parse(EXAMPLE)) == 40


def run_part2():
    print("Part 2:", count_inputs(2026, parse(read_file("day11.txt"))))


def main():
    check_example_part1()
    run_part1()
    check_example_part2()
    run_part2()


if __name__ == "__main__":
    main()
