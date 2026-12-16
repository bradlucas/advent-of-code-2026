#!/usr/bin/env python3

from collections import Counter
from functools import reduce


filename = "day01.txt"

lst = []

def read_file(fname):
    with open(fname) as f:
        numbers = [int(x) for x in f.read().split()]
        return numbers

# multiply
def multiply_nums(nums):
    return reduce(lambda x, y: x*y, nums)

# extract values
def extract_values(counts):
    return list(map(lambda x: x[0], counts))

def get_three_most_common(lst):
    # the three most common
    counts = Counter(lst).most_common()[:3]
    return counts

lst = read_file("day01.txt")

v = multiply_nums(extract_values(get_three_most_common(read_file(filename))))

print(v)



def get_three_least_common(lst):
    # the three most common
    counts = Counter(lst).most_common()[-3:]
    return counts


v = multiply_nums(extract_values(get_three_least_common(read_file(filename))))
print(v)
