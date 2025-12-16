import time
from typing import Any

from utils.input import read_day_input


def part1() -> Any:
    input = read_day_input(2).split(",")

    invalid_ids = []

    for id_range in input:
        start_str, end_str = id_range.split("-")
        start = int(start_str.strip())
        end = int(end_str.strip())

        for id in range(start, end + 1):
            id_str = str(id)

            # Odd ids are always valid
            if len(id_str) % 2 != 0:
                continue

            mid = len(id_str) // 2
            left = id_str[:mid]
            right = id_str[mid:]

            if left == right:
                invalid_ids.append(id)

    return sum(invalid_ids)


def part2() -> Any:
    input = read_day_input(2).split(",")

    invalid_ids = []

    for id_range in input:
        start_str, end_str = id_range.split("-")
        start = int(start_str.strip())
        end = int(end_str.strip())

        for id in range(start, end + 1):
            id_str = str(id)

            number_of_parts = 2 if len(id_str) % 2 == 0 else 3
            max_number_of_parts = len(id_str)

            while number_of_parts <= max_number_of_parts:
                part_length = len(id_str) // number_of_parts
                if part_length * number_of_parts != len(id_str):
                    number_of_parts += 1
                    continue

                parts = [
                    id_str[i * part_length : (i + 1) * part_length]
                    for i in range(number_of_parts)
                ]

                if all(part == parts[0] for part in parts):
                    invalid_ids.append(id)
                    break

                number_of_parts += 1

    return sum(invalid_ids)


if __name__ == "__main__":
    before = time.time()
    part1_result = part1()
    after = time.time()
    print(f"Part 1: {part1_result} (took {(after - before) * 1000:.2f}ms)")

    before = time.time()
    part2_result = part2()
    after = time.time()
    print(f"Part 2: {part2_result} (took {(after - before) * 1000:.2f}ms)")
