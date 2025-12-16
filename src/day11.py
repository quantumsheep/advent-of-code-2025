import functools
import time
from typing import Any

from utils.graph import Graph
from utils.input import read_day_input


@functools.cache
def paths_from_node_to_node(
    graph: Graph[str],
    start_node: str,
    end_node: str,
) -> int:
    if start_node == end_node:
        return 1

    total = 0

    for edge in graph.edges_from(start_node):
        total += paths_from_node_to_node(
            graph=graph,
            start_node=edge.to_node,
            end_node=end_node,
        )

    return total


def part1() -> Any:
    lines = read_day_input(11, 1).splitlines()

    graph = Graph[str](directed=True)

    for line in lines:
        input_node, output_nodes_str = line.split(": ")
        output_nodes = output_nodes_str.split()

        graph.add_node(input_node)

        for output_node in output_nodes:
            graph.add_node(output_node)
            graph.add_edge(input_node, output_node)

    total_paths = paths_from_node_to_node(graph, "you", "out")
    return total_paths


def part2() -> Any:
    lines = read_day_input(11, 2).splitlines()

    graph = Graph[str](directed=True)

    for line in lines:
        input_node, output_nodes_str = line.split(": ")
        output_nodes = output_nodes_str.split()

        graph.add_node(input_node)

        for output_node in output_nodes:
            graph.add_node(output_node)
            graph.add_edge(input_node, output_node)

    total_paths = paths_from_node_to_node(graph, "svr", "dac") * paths_from_node_to_node(graph, "dac", "fft") * paths_from_node_to_node(graph, "fft", "out")
    total_paths += paths_from_node_to_node(graph, "svr", "fft") * paths_from_node_to_node(graph, "fft", "dac") * paths_from_node_to_node(graph, "dac", "out")
    return total_paths


if __name__ == "__main__":
    before = time.time()
    part1_result = part1()
    after = time.time()
    print(f"Part 1: {part1_result} (took {(after - before) * 1000:.2f}ms)")

    before = time.time()
    part2_result = part2()
    after = time.time()
    print(f"Part 2: {part2_result} (took {(after - before) * 1000:.2f}ms)")
