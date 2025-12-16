import time
from typing import Any

from utils.grid import GRID_DIRECTIONS, Grid
from utils.input import read_day_input


def part1() -> Any:
    grid = Grid.from_raw(read_day_input(4))

    accessible_rolls = 0

    for y, x in grid.cells_with_value("@"):
        adjacent_paper_rolls = 0

        for dy, dx in GRID_DIRECTIONS:
            ny, nx = y + dy, x + dx

            if grid.is_out_of_bounds((ny, nx)):
                continue

            if grid[ny, nx] == "@":
                adjacent_paper_rolls += 1

                if adjacent_paper_rolls >= 4:
                    break

        if adjacent_paper_rolls < 4:
            accessible_rolls += 1

    return accessible_rolls


def part2() -> Any:
    grid = Grid.from_raw(read_day_input(4))

    removed_paper_rolls = 0

    while True:
        next_grid = grid.clone()

        for y, x in grid.cells_with_value("@"):
            adjacent_paper_rolls = 0

            for dy, dx in GRID_DIRECTIONS:
                ny, nx = y + dy, x + dx

                if grid.is_out_of_bounds((ny, nx)):
                    continue

                if grid[ny, nx] == "@":
                    adjacent_paper_rolls += 1

                    if adjacent_paper_rolls >= 4:
                        break

            if adjacent_paper_rolls < 4:
                removed_paper_rolls += 1
                next_grid[y, x] = "."

        if next_grid == grid:
            break

        grid = next_grid

    return removed_paper_rolls


if __name__ == "__main__":
    before = time.time()
    part1_result = part1()
    after = time.time()
    print(f"Part 1: {part1_result} (took {(after - before) * 1000:.2f}ms)")

    before = time.time()
    part2_result = part2()
    after = time.time()
    print(f"Part 2: {part2_result} (took {(after - before) * 1000:.2f}ms)")
