import time
from typing import Any

from utils.calculator import Calculator
from utils.input import read_day_input


def part1() -> Any:
    lines = read_day_input(6).splitlines()

    numbers: list[list[int]] = [[] for _ in range(len(lines[0].split()))]
    symbols: list[str] = lines[-1].split()

    for line in lines[:-1]:
        line_numbers = line.split()

        for i, num_str in enumerate(line_numbers):
            numbers[i].append(int(num_str))

    total = 0
    for i, symbol in enumerate(symbols):
        if symbol == "+":
            total += sum(numbers[i])
        elif symbol == "*":
            product = 1
            for num in numbers[i]:
                product *= num
            total += product
        else:
            raise ValueError(f"Unknown symbol: {symbol}")

    return total


def part2() -> Any:
    lines = read_day_input(6).splitlines()

    symbols = lines[-1].split()
    numbers: list[list[int]] = []

    columns: list[int] = []
    for x in range(len(lines[0])):
        if all(lines[y][x] == " " for y in range(len(lines))):
            numbers.append(columns)
            columns = []
            continue

        column = 0
        for y in range(len(lines) - 1):
            cell = lines[y][x]
            if cell == " ":
                continue

            column = column * 10 + int(cell)

        columns.append(column)

    numbers.append(columns)

    total = 0
    for i, symbol in enumerate(symbols):
        total += Calculator.apply_symbol(symbol, numbers[i])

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
