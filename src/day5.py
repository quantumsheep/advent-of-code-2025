import time
from typing import Any

from utils.input import read_day_input


def part1() -> Any:
    ranges_str, ids = read_day_input(5).split("\n\n")

    ranges: list[tuple[int, int]] = []
    for line in ranges_str.splitlines():
        start_str, end_str = line.split("-")
        start, end = int(start_str), int(end_str)

        ranges.append((start, end))

    ids = list(map(int, ids.splitlines()))

    valid_ids_count = 0
    for id in ids:
        for start, end in ranges:
            if start <= id <= end:
                valid_ids_count += 1
                break

    return valid_ids_count


def part2() -> Any:
    ranges_str, _ = read_day_input(5).split("\n\n")

    ranges: list[tuple[int, int]] = []
    for line in ranges_str.splitlines():
        start_str, end_str = line.split("-")
        start, end = int(start_str), int(end_str)

        # Merge overlapping ranges
        for i in range(len(ranges) - 1, -1, -1):
            existing_start, existing_end = ranges[i]

            # New range fully covers existing range
            if start <= existing_start and existing_end <= end:
                ranges.pop(i)
            # Existing range fully covers new range
            elif existing_start <= start and end <= existing_end:
                start = existing_start
                end = existing_end

                ranges.pop(i)
            # Ranges overlap on the left
            elif existing_start <= start <= existing_end:
                start = existing_start
                end = max(existing_end, end)

                ranges.pop(i)
            # Ranges overlap on the right
            elif existing_start <= end <= existing_end:
                start = min(existing_start, start)
                end = existing_end

                ranges.pop(i)

        ranges.append((start, end))

    fresh_ids_count = 0
    for i, (start, end) in enumerate(ranges):
        fresh_ids_count += end - start + 1

    return fresh_ids_count


if __name__ == "__main__":
    before = time.time()
    part1_result = part1()
    after = time.time()
    print(f"Part 1: {part1_result} (took {(after - before) * 1000:.2f}ms)")

    before = time.time()
    part2_result = part2()
    after = time.time()
    print(f"Part 2: {part2_result} (took {(after - before) * 1000:.2f}ms)")
