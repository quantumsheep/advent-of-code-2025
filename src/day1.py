import time
from typing import Any

from utils.input import read_day_input


def part1() -> Any:
    input = read_day_input(1).splitlines()

    dial = 50
    number_of_0s = 0

    for line in input:
        direction = line[0]
        steps = int(line[1:])

        if direction == "R":
            dial += steps
        elif direction == "L":
            dial -= steps

        dial = dial % 100

        if dial == 0:
            number_of_0s += 1

    return number_of_0s


def part2() -> Any:
    input = read_day_input(1).splitlines()

    dial = 50
    number_of_0s = 0

    for line in input:
        direction = line[0]
        steps = int(line[1:])

        if steps == 0:
            continue

        if direction == "R":
            next_dial = dial + steps
            times_around = abs(next_dial) // 100
        elif direction == "L":
            next_dial = dial - steps
            times_around = abs(next_dial) // 100
            if dial > 0 and next_dial <= 0:
                times_around += 1

        number_of_0s += times_around
        dial = next_dial % 100

    return number_of_0s


if __name__ == "__main__":
    before = time.time()
    part1_result = part1()
    after = time.time()
    print(f"Part 1: {part1_result} (took {(after - before) * 1000:.2f}ms)")

    before = time.time()
    part2_result = part2()
    after = time.time()
    print(f"Part 2: {part2_result} (took {(after - before) * 1000:.2f}ms)")
