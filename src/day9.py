import time
from typing import Any

from utils.geometry import Geometry
from utils.input import read_day_input

Position2D = tuple[int, int]


def inclusive_area(pos1: Position2D, pos2: Position2D) -> int:
    distance_x = abs(pos1[0] - pos2[0]) + 1
    distance_y = abs(pos1[1] - pos2[1]) + 1
    return distance_x * distance_y


def part1() -> Any:
    lines = read_day_input(9).splitlines()

    positions = []
    for line in lines:
        x, y = map(int, line.split(","))
        positions.append((x, y))

    largest_area = 0
    for i in range(len(positions) - 1):
        for j in range(i + 1, len(positions)):
            pos1 = positions[i]
            pos2 = positions[j]

            area = inclusive_area(pos1, pos2)

            if area > largest_area:
                largest_area = area

    return largest_area


def part2() -> Any:
    lines = read_day_input(9).splitlines()

    polygon = Geometry()
    for line in lines:
        x, y = map(int, line.split(","))
        polygon.add_point((x, y))

    polygon = polygon.compacted()

    rectangles: list[Geometry] = []
    for i in range(len(polygon.points) - 1):
        for j in range(i + 1, len(polygon.points)):
            start = polygon.points[i]
            end = polygon.points[j]

            corners = [
                (min(start[0], end[0]), min(start[1], end[1])),
                (max(start[0], end[0]), min(start[1], end[1])),
                (max(start[0], end[0]), max(start[1], end[1])),
                (min(start[0], end[0]), max(start[1], end[1])),
            ]

            rectangle = Geometry(points=corners)
            rectangles.append(rectangle)

    rectangles = sorted(rectangles, key=lambda rect: rect.area(), reverse=True)

    for rect in rectangles:
        if polygon.contains(rect):
            top_left = polygon.original_point(rect.points[0])
            bottom_right = polygon.original_point(rect.points[2])

            return inclusive_area(
                (int(top_left[0]), int(top_left[1])),
                (int(bottom_right[0]), int(bottom_right[1])),
            )

    return None


if __name__ == "__main__":
    before = time.time()
    part1_result = part1()
    after = time.time()
    print(f"Part 1: {part1_result} (took {(after - before) * 1000:.2f}ms)")

    before = time.time()
    part2_result = part2()
    after = time.time()
    print(f"Part 2: {part2_result} (took {(after - before) * 1000:.2f}ms)")
