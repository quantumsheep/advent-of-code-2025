import time
from typing import Any

from utils.input import read_day_input


def part1() -> Any:
    banks = read_day_input(3).splitlines()

    total = 0

    for bank in banks:
        batteries = list(map(int, bank))

        top = 0
        for i in range(len(batteries) - 1):
            for j in range(i + 1, len(batteries)):
                left = batteries[i]
                right = batteries[j]

                value = left * 10 + right
                if value > top:
                    top = value

        total += top

    return total


def part2() -> Any:
    banks = read_day_input(3).splitlines()

    total = 0

    for bank in banks:
        batteries = list(map(int, bank))

        digit_indexes = []
        while len(digit_indexes) < 12:
            start_index = digit_indexes[-1] + 1 if len(digit_indexes) > 0 else 0
            end_index = len(batteries) - (12 - len(digit_indexes))

            top_index = start_index
            for i in range(start_index + 1, end_index + 1):
                if batteries[i] > batteries[top_index]:
                    top_index = i

            digit_indexes.append(top_index)

        value = int("".join(str(batteries[i]) for i in digit_indexes))
        total += value

    return total


if __name__ == "__main__":
    before = time.time()
    part1_result = part1()
    after = time.time()
    print(f"Part 1: {part1_result} (took {(after - before) * 1000:.2f}ms)")

    before = time.time()
    part2_result = part2()
    after = time.time()
    print(f"Part 2: {part2_result} (took {(after - before) * 1000:.2f}ms)")
