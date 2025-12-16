import time
from typing import Any

from utils.grid import Grid
from utils.input import read_day_input


def part1() -> Any:
    grid = Grid.from_raw(read_day_input(7))

    number_of_splits = 0
    for y, row in grid.rows():
        if y == grid.height - 1:
            continue

        for x, cell in enumerate(row):
            is_beam = cell == "S" or cell == "|"
            if not is_beam:
                continue

            below_cell_position = (y + 1, x)
            bellow_cell = grid[below_cell_position]

            if bellow_cell == ".":
                grid[y + 1, x] = "|"
            elif bellow_cell == "^":
                number_of_splits += 1

                left_cell_position = (y + 1, x - 1)
                right_cell_position = (y + 1, x + 1)

                if not grid.is_out_of_bounds(left_cell_position):
                    grid[left_cell_position] = "|"

                if not grid.is_out_of_bounds(right_cell_position):
                    grid[right_cell_position] = "|"

    return number_of_splits


def part2() -> Any:
    grid = Grid.from_raw(read_day_input(7))
    beams = Grid[int].from_size(grid.height, grid.width, fill_value=0)

    start_cell = next(grid.cells_with_value("S"))
    beams[start_cell] = 1

    for y, row in grid.rows():
        if y == grid.height - 1:
            continue

        for x, _ in enumerate(row):
            beam = beams[y, x]
            if beam == 0:
                continue

            below_cell_position = (y + 1, x)
            bellow_cell = grid[below_cell_position]

            if bellow_cell == ".":
                beams[y + 1, x] += beam
            elif bellow_cell == "^":
                left_cell_position = (y + 1, x - 1)
                right_cell_position = (y + 1, x + 1)

                if not grid.is_out_of_bounds(left_cell_position):
                    beams[left_cell_position] += beam

                if not grid.is_out_of_bounds(right_cell_position):
                    beams[right_cell_position] += beam

    return sum(beam for beam in beams[beams.height - 1])


if __name__ == "__main__":
    before = time.time()
    part1_result = part1()
    after = time.time()
    print(f"Part 1: {part1_result} (took {(after - before) * 1000:.2f}ms)")

    before = time.time()
    part2_result = part2()
    after = time.time()
    print(f"Part 2: {part2_result} (took {(after - before) * 1000:.2f}ms)")
