#!/usr/bin/env python3
"""https://adventofcode.com/2026/day/2"""

from itertools import cycle, islice

waypoints_string = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

# infinite list of waypoints
waypoints = cycle(waypoints_string)

def read_file(fname):
    content = ""
    with open(fname) as f:
        content = f.read()
    return content.strip()

sentinel = object()

# Iterate over the program looking for each new color while keeping count of the steps
def run(program, waypoints):
    cnt = 0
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
    assert run(iter("obbvb"), cycle(waypoints_string)) == 16
    assert run(iter("roygbv"), cycle(waypoints_string)) == 11
    assert run(iter("vbgyor"), cycle(waypoints_string)) == 30
    assert run(iter("vvvvvv"), cycle(waypoints_string)) == 35

def run_part1(filename):
    program = iter(read_file(filename))
    print("Part 1: ", run(program, cycle(waypoints_string)))

# ----------------------------------------------------------------------------------------------------
#
# r o y g b v | r o y g b v | r o y g b v | r o y g b v

# Original program
# r y b r y b
#
# Rearranged program to maximize travel
# r r b b y y
#
# 6 6 4 6 4 6 = 32
#
#
# Starting at r what is the farthest next color, r then v, b, g, y, o
#
# Sort program into this pattern
# r v b g y o

alphabet = "rvbgyo"

def sort(l):
    return sorted(l, key=lambda word: [alphabet.index(c) for c in word])

# run(iter(['r', 'r', 'b', 'b', 'y', 'y']), cycle(waypoints_string))


def check_examples_part2():
    assert run(iter(sort("rybryb")), cycle(waypoints_string)) == 32
    assert run(iter(sort("vrvbvg")), cycle(waypoints_string)) == 33
    assert run(iter(sort("groovyyoyo")), cycle(waypoints_string)) == 55
    assert run(iter(sort("roygbvroygbvroygbv")), cycle(waypoints_string)) == 103

def run_part2(filename):
    print("Part 2: ", run(iter(sort(read_file(filename))), cycle(waypoints_string)))


def main():
    filename = "day02-test.txt"
    check_examples_part1()
    run_part1(filename)

    check_examples_part2()
    run_part2(filename)


if __name__ == "__main__":
    main()
