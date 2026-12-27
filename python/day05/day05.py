#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/5"""

from pathlib import Path


def parse(text):
    return text.split()


def read_file(fname):
    return parse(Path(fname).read_text())


def num(value, a):
    """[A] Append A to display value"""
    return int(str(value) + a)


def mul(value, a):
    """[*A] Multiply display value by A"""
    return value * int(a)


def div(value, a):
    """[/A] Divide display value by A rounded down"""
    return value // int(a)


def rep(value, a, b):
    """[A->B] Replace all instances of A with B"""
    return int(str(value).replace(a, b))


def to_octal(value):
    """[oct] Replace displayed value with its octal representation"""
    return int(format(value, "o"))


def bksp(value):
    """[bksp] Remove right most digit. If one digit then replace with 0"""
    return value // 10


def press(button, value):
    """Return the display value after pressing button."""
    name = button.strip("[]")
    if name == "oct":
        return to_octal(value)
    if name == "bksp":
        return bksp(value)
    if name.startswith("*"):
        return mul(value, name[1:])
    if name.startswith("/"):
        return div(value, name[1:])
    if "->" in name:
        a, b = name.split("->")
        return rep(value, a, b)
    return num(value, name)


def reachable_numbers(buttons, presses):
    """Return every number reachable from 0 in at most this many presses."""
    seen = {0}
    for _ in range(presses):
        seen |= {press(button, value) for value in seen for button in buttons}
    return seen


def check_example_part1():
    s = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    assert sum(reachable_numbers(parse(s), 3)) == 4268


def main():
    check_example_part1()
    buttons = read_file("day05.txt")
    print("Part 1:", sum(reachable_numbers(buttons, 3)))


if __name__ == "__main__":
    main()
