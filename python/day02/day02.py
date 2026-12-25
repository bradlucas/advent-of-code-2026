#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/2"""

from pathlib import Path

COLORS = "roygbv"


def read_file(fname):
    return Path(fname).read_text().strip()


def count_steps(program):
    """Return the steps needed to visit each color in order, starting at r.

    Number the colors by position:

    r o y g b v
    0 1 2 3 4 5
    """
    position = steps = 0    # start at 'r', no steps yet
    for color in program:
        target = COLORS.index(color)
        # -1 then +1 makes a repeated color a full lap of 6, not 0
        steps += (target - position - 1) % len(COLORS) + 1
        position = target   # the next move starts here
    return steps


def check_examples_part1():
    assert count_steps("obbvb") == 16
    assert count_steps("roygbv") == 11
    assert count_steps("vbgyor") == 30
    assert count_steps("vvvvvv") == 35


def run_part1(filename):
    program = read_file(filename)
    print("Part 1:", count_steps(program))


def maximize_travel(program):
    """Reorder the program so that it takes the most steps.

    The farthest next color is the same one again (6 steps), then the
    one just behind it (5 steps). So group the repeats and walk the wheel
    backwards, starting from r: r v b g y o
    """
    alphabet = "rvbgyo"
    return sorted(program, key=alphabet.index)


def check_examples_part2():
    assert count_steps(maximize_travel("rybryb")) == 32
    assert count_steps(maximize_travel("vrvbvg")) == 33
    assert count_steps(maximize_travel("groovyyoyo")) == 55
    assert count_steps(maximize_travel("roygbvroygbvroygbv")) == 103


def run_part2(filename):
    print("Part 2:", count_steps(maximize_travel(read_file(filename))))


def main():
    filename = "day02.txt"
    check_examples_part1()
    run_part1(filename)

    check_examples_part2()
    run_part2(filename)


if __name__ == "__main__":
    main()
