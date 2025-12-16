import time
from typing import Any

from utils.grid import Grid
from utils.input import read_day_input

Size = tuple[int, int]


def part1() -> Any:
    parts = read_day_input(12).split("\n\n")

    areas: list[tuple[Size, list[int]]] = []
    for part in parts.pop().splitlines():
        size, indexes = part.split(": ")
        width, height = map(int, size.split("x"))
        presents_counts = list(map(int, indexes.split()))

        areas.append(((width, height), presents_counts))
        print(f"Area size: {width}x{height}, needed presents: {presents_counts}")

    presents: list[Grid[str]] = []
    for part in parts:
        present_areas = part.splitlines()[1:]  # Skip the first line
        grid = Grid.from_raw("\n".join(present_areas))

        presents.append(grid)

    fitting_count = 0

    for size, presents_counts in areas:
        max_area = size[0] * size[1]
        presents_area = 0

        for i, presents_count in enumerate(presents_counts):
            if presents_count == 0:
                continue

            present = presents[i]
            present_area = len(list(present.cells_with_value("#")))

            presents_area += present_area * presents_count

        if presents_area <= max_area:
            fitting_count += 1

        print(f"Required area: {max_area}, presents area: {presents_area}")

    return fitting_count

def part2() -> Any:
    lines = read_day_input(12).splitlines()

    pass


if __name__ == "__main__":
    before = time.time()
    part1_result = part1()
    after = time.time()
    print(f"Part 1: {part1_result} (took {(after - before) * 1000:.2f}ms)")

    before = time.time()
    part2_result = part2()
    after = time.time()
    print(f"Part 2: {part2_result} (took {(after - before) * 1000:.2f}ms)")
