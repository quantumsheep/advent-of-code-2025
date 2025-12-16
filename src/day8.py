import math
import time
from typing import Any

from utils.calculator import Calculator
from utils.graph import Graph
from utils.input import read_day_input

Position3D = tuple[int, int, int]


def euclidian_distance(p1: Position3D, p2: Position3D) -> float:
    p1_x, p1_y, p1_z = p1
    p2_x, p2_y, p2_z = p2

    return math.sqrt((p1_x - p2_x) ** 2 + (p1_y - p2_y) ** 2 + (p1_z - p2_z) ** 2)


def pairs_by_distance(
    nodes: list[Position3D],
) -> list[tuple[Position3D, Position3D]]:
    pairs: list[tuple[Position3D, Position3D]] = []

    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            pairs.append((nodes[i], nodes[j]))

    pairs.sort(key=lambda pair: euclidian_distance(pair[0], pair[1]))
    return pairs


def part1() -> Any:
    lines = read_day_input(8).splitlines()

    graph = Graph[Position3D]()

    for line in lines:
        x, y, z = map(int, line.split(","))
        graph.add_node((x, y, z))

    pairs = pairs_by_distance(list(graph.nodes()))

    connections = 0
    for box1, box2 in pairs:
        graph.add_edge(box1, box2)

        connections += 1
        if connections == 1000:
            break

    groups = sorted(graph.groups(), key=lambda g: len(g), reverse=True)
    return Calculator.product([len(group) for group in groups[:3]])


def part2() -> Any:
    lines = read_day_input(8).splitlines()

    graph = Graph[Position3D]()

    for line in lines:
        x, y, z = map(int, line.split(","))
        graph.add_node((x, y, z))

    pairs = pairs_by_distance(list(graph.nodes()))

    for box1, box2 in pairs:
        graph.add_edge(box1, box2)

        if len(graph.groups()) == 1:
            break

    return box1[0] * box2[0]


if __name__ == "__main__":
    before = time.time()
    part1_result = part1()
    after = time.time()
    print(f"Part 1: {part1_result} (took {(after - before) * 1000:.2f}ms)")

    before = time.time()
    part2_result = part2()
    after = time.time()
    print(f"Part 2: {part2_result} (took {(after - before) * 1000:.2f}ms)")
