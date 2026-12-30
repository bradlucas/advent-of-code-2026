# Advent of Code 2026

My Python solutions to [Advent of Code 2026](https://adventofcode.com/2026).

**Stars: 24 of 24** ⭐

## Progress

| Day                                        | Solution                          |           Part 1 |           Part 2 | Stars | Approach                                                             |
|:------------------------------------------:|:---------------------------------:|-----------------:|-----------------:|:-----:|----------------------------------------------------------------------|
| [1](https://adventofcode.com/2026/day/1)   | [day01.py](python/day01/day01.py) |        114404778 |        301848182 | ⭐⭐  | Rank numbers by frequency with `Counter`                             |
| [2](https://adventofcode.com/2026/day/2)   | [day02.py](python/day02/day02.py) |             3969 |             6463 | ⭐⭐  | Step around a color wheel; sort to maximize travel                   |
| [3](https://adventofcode.com/2026/day/3)   | [day03.py](python/day03/day03.py) |              374 |             1920 | ⭐⭐  | Treat pairs of points as edges; rotate 90° to find the other corners |
| [4](https://adventofcode.com/2026/day/4)   | [day04.py](python/day04/day04.py) |             7934 |             1684 | ⭐⭐  | Find the shortest repeating pattern, with wildcards                  |
| [5](https://adventofcode.com/2026/day/5)   | [day05.py](python/day05/day05.py) |            25131 |         40235559 | ⭐⭐  | Find reachable numbers from button commands                          |
| [6](https://adventofcode.com/2026/day/6)   | [day06.py](python/day06/day06.py) |             1555 |            30,50 | ⭐⭐  | Measure steps from the corners to place every light on a grid        |
| [7](https://adventofcode.com/2026/day/7)   | [day07.py](python/day07/day07.py) |      14770,18422 |      10783,16349 | ⭐⭐  | Locate nodes in passes; solve simultaneous equations for the rest    |
| [8](https://adventofcode.com/2026/day/8)   | [day08.py](python/day08/day08.py) | dqgcpfcbfqgcbvdq | pfvdqgbcpfvdqqfb | ⭐⭐  | Trace each letter back to the seed instead of building the string    |
| [9](https://adventofcode.com/2026/day/9)   | [day09.py](python/day09/day09.py) |       8117765593 |       8827908951 | ⭐⭐  | Repair tiles from their neighbors; block early loops to get one loop |
| [10](https://adventofcode.com/2026/day/10) | [day10.py](python/day10/day10.py) |      35693199360 |        881654400 | ⭐⭐  | Search one robot at a time, then all together with A\*               |
| [11](https://adventofcode.com/2026/day/11) | [day11.py](python/day11/day11.py) |          6410713 |  135989496682838 | ⭐⭐  | Run the program on whole ranges of values, counting the overlaps     |
| [12](https://adventofcode.com/2026/day/12) | [day12.py](python/day12/day12.py) |  918417571642790 |                – | ⭐⭐  | Measure steps between the sides of each room, one size at a time     |

Day 12 has no part 2 puzzle; its second star comes from finishing all the others.

Everyone gets different puzzle input, so your answers will differ from mine.

## Running a solution

You need Python 3.10 or later. There is nothing else to install.

Puzzle inputs aren't included, because Advent of Code
[asks people not to share them](https://adventofcode.com/about). To run a day:

1. Download your own input from the puzzle page.
2. Save it as `dayNN.txt` in that day's folder, for example `python/day02/day02.txt`.
3. Run the script from inside that folder:

   ```bash
   cd python/day02
   python3 day02.py
   ```

## Layout

```
python/
  dayNN/
    dayNN.py         solution
    dayNN-test.txt   example from the puzzle page (some days)
    dayNN.txt        your input (ignored by git)
```
