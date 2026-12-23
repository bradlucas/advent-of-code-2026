#!/usr/bin/env python3

from collections import Counter
from functools import reduce


def read_file(fname):
    with open(fname) as f:
        return [int(x) for x in f.read().split()]

def multiply_nums(nums):
    return reduce(lambda x, y: x*y, nums)

def extract_values(counts):
    return [val for val, _ in counts]

def get_n_most_common(lst, n, most=True):
    if most:
        counts = Counter(lst).most_common()[:n]
    else:
        counts = Counter(lst).most_common()[-n:]
    return counts


if __name__ == "__main__":
    filename = "day01.txt"
    data = read_file(filename)

    v = multiply_nums(extract_values(get_n_most_common(data, 3, True)))
    print("Part 1", v)

    v = multiply_nums(extract_values(get_n_most_common(data, 3, False)))
    print("Part 2", v)
