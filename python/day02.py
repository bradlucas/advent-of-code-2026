#!/usr/bin/env python3

from collections import Counter
from functools import reduce
from itertools import cycle, islice


waypoints_string = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

# infinite list of waypoints
waypoints = cycle(waypoints_string)

# https://adventofcode.com/2026/day/2/input
filename = "day02-test.txt"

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
    # loop over the waypoints
    while (pos := next(waypoints)):
        if cnt > 0 and pos == cmd:
            cmd = next(program, sentinel)
            if cmd is sentinel:
                break
        cnt += 1
    return cnt

program = iter("obbvb")
print(run(program, cycle(waypoints_string)))

program = iter("roygbv")
print(run(program, cycle(waypoints_string)))

program = iter("vbgyor")
print(run(program, cycle(waypoints_string)))

program = iter("vvvvvv")
print(run(program, cycle(waypoints_string)))

program = iter(read_file(filename))
print(run(program, cycle(waypoints_string)))
