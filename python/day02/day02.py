#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/2"""

from itertools import cycle

WAYPOINTS_STRING = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"


def read_file(fname):
    content = ""
    with open(fname) as f:
        content = f.read()
    return content.strip()

def count_steps(program):
    """Iterate over the program looking for each new color while keeping count of the steps"""
    cnt = 0
    if not program:
        return 0

    # Substractin the sets of the program from the colors will leave an unknown color which is an error
    if unknown := set(program) - set(WAYPOINTS_STRING):
        raise ValueError(f"unknown colors:  {unknown}")

    program = iter(program)
    waypoints = cycle(WAYPOINTS_STRING)
    sentinel = object()
    cmd = next(program, sentinel)
    # loop over the waypoints``
    while (pos := next(waypoints)):
        if cnt > 0 and pos == cmd:
            cmd = next(program, sentinel)
            if cmd is sentinel:
                break
        cnt += 1
    return cnt

def check_examples_part1():
    assert count_steps("obbvb") == 16
    assert count_steps("roygbv") == 11
    assert count_steps("vbgyor") == 30
    assert count_steps("vvvvvv") == 35

def run_part1(filename):
    program = read_file(filename)
    print("Part 1: ", count_steps(program))



def maximize_travel(program):
    """Reorder the program so that it takes the most steps

    Starting at r what is the farthest next color, r then v, b, g, y, o
    Sort program into this pattern
    r v b g y o

    This is the reverse of the color pattern in the WAYPOINTS_STRING

    """
    alphabet = "rvbgyo"
    return sorted(program, key=lambda word: [alphabet.index(c) for c in word])

def check_examples_part2():
    assert count_steps(maximize_travel("rybryb")) == 32
    assert count_steps(maximize_travel("vrvbvg")) == 33
    assert count_steps(maximize_travel("groovyyoyo")) == 55
    assert count_steps(maximize_travel("roygbvroygbvroygbv")) == 103

def run_part2(filename):
    print("Part 2: ", count_steps(maximize_travel(read_file(filename))))

def main():
    filename = "day02-test.txt"
    check_examples_part1()
    run_part1(filename)

    check_examples_part2()
    run_part2(filename)


if __name__ == "__main__":
    main()
