from dataclasses import dataclass, field
from typing import Generator, Generic, TypeVar
import matplotlib.pyplot as plt
import networkx as nx

T = TypeVar("T")


class DuplicateEdgeError(Exception):
    pass


@dataclass(kw_only=True)
class Edge(Generic[T]):
    from_node: T
    to_node: T

    def __hash__(self) -> int:
        return hash((self.from_node, self.to_node))


@dataclass(kw_only=True)
class Graph(Generic[T]):
    directed: bool = False
    weighted: bool = False

    _nodes: set[T] = field(default_factory=set)
    _edges: set[Edge[T]] = field(default_factory=set)
    _edges_from: dict[T, set[Edge[T]]] = field(default_factory=dict)
    _edges_to: dict[T, set[Edge[T]]] = field(default_factory=dict)
    _weights: dict[Edge[T], float] = field(default_factory=dict)

    def clone(self) -> "Graph[T]":
        new_graph = Graph[T](directed=self.directed, weighted=self.weighted)

        for node in self._nodes:
            new_graph.add_node(node)

        for edge in self._edges:
            weight = self._weights.get(edge)
            new_graph.add_edge(edge.from_node, edge.to_node, weight)

        return new_graph

    def add_node(self, node: T) -> None:
        if node in self._nodes:
            return  # Ignore duplicate nodes

        self._nodes.add(node)

        self._edges_from[node] = set()
        self._edges_to[node] = set()

    def remove_node(self, node: T) -> None:
        if node not in self._nodes:
            return  # Ignore non-existent nodes

        # Remove all edges from and to this node
        for edge in list(self._edges_from[node]):
            self._edges.remove(edge)
            del self._weights[edge]
            self._edges_to[edge.to_node].remove(edge)

        for edge in list(self._edges_to[node]):
            self._edges.remove(edge)
            del self._weights[edge]
            self._edges_from[edge.from_node].remove(edge)

        del self._edges_from[node]
        del self._edges_to[node]
        self._nodes.remove(node)

    def add_edge(self, from_node: T, to_node: T, weight: float | None = None) -> None:
        if from_node not in self._nodes:
            raise ValueError(f"Node {from_node} not in graph")
        if to_node not in self._nodes:
            raise ValueError(f"Node {to_node} not in graph")
        if self.weighted and weight is None:
            raise ValueError("Weight must be provided for weighted graphs")
        if not self.weighted and weight is not None:
            raise ValueError("Weight cannot be provided for unweighted graphs")

        edge = Edge(from_node=from_node, to_node=to_node)
        if edge in self._edges:
            raise DuplicateEdgeError(f"Edge {edge} already exists in graph")

        self._edges.add(edge)
        self._edges_from[from_node].add(edge)
        self._edges_to[to_node].add(edge)

        if weight is not None:
            self._weights[edge] = weight

        if not self.directed:
            inverse_edge = Edge(from_node=to_node, to_node=from_node)
            if inverse_edge in self._edges:
                raise DuplicateEdgeError(f"Edge {inverse_edge} already exists in graph")

            self._edges.add(inverse_edge)
            self._edges_from[to_node].add(inverse_edge)
            self._edges_to[from_node].add(inverse_edge)

            if weight is not None:
                self._weights[inverse_edge] = weight

    def nodes(self) -> set[T]:
        return self._nodes
    
    def edges(self) -> set[Edge[T]]:
        return self._edges

    def edges_from(self, node: T) -> Generator[Edge[T], None, None]:
        if node not in self._nodes:
            raise ValueError(f"Node {node} not in graph")

        for edge in self._edges_from[node]:
            yield edge

    def edges_to(self, node: T) -> Generator[Edge[T], None, None]:
        if node not in self._nodes:
            raise ValueError(f"Node {node} not in graph")

        for edge in self._edges_to[node]:
            yield edge

    def weight(self, edge: Edge[T]) -> float:
        return self._weights.get(edge, 1.0)

    def groups(self) -> list[set[T]]:
        groups: dict[int, set[T]] = {}

        node_group_map_id = 0
        node_group_map: dict[T, int] = {}

        for node in self._nodes:
            group_id = node_group_map.get(node)
            if group_id is None:
                group_id = node_group_map_id
                node_group_map_id += 1

                groups[group_id] = {node}

                node_group_map[node] = group_id

            group = groups[group_id]

            for edge in self.edges_from(node):
                neightbor_group_id = node_group_map.get(edge.to_node)

                if neightbor_group_id is not None:
                    # If neighbor is already in the same group, skip
                    if neightbor_group_id == group_id:
                        continue

                    # If neightbor is already in a group, merge groups
                    for member in groups[neightbor_group_id]:
                        group.add(member)
                        node_group_map[member] = group_id

                    del groups[neightbor_group_id]
                    continue

                group.add(edge.to_node)
                node_group_map[edge.to_node] = group_id

        return list(groups.values())

    def connected(self, node1: T, node2: T) -> bool:
        if node1 not in self._nodes:
            raise ValueError(f"Node {node1} not in graph")
        if node2 not in self._nodes:
            raise ValueError(f"Node {node2} not in graph")

        visited: set[T] = set()
        to_visit: list[T] = [node1]

        while to_visit:
            current = to_visit.pop()
            if current == node2:
                return True

            visited.add(current)

            for neighbor in self.edges_from(current):
                if neighbor not in visited:
                    to_visit.append(neighbor.to_node)

        return False

    def plot(self) -> None:
        nx_graph = nx.DiGraph() if self.directed else nx.Graph()

        for node in self._nodes:
            nx_graph.add_node(node)

        for edge in self._edges:
            weight = self._weights.get(edge)
            if weight is not None:
                nx_graph.add_edge(edge.from_node, edge.to_node, weight=weight)
            else:
                nx_graph.add_edge(edge.from_node, edge.to_node)

        # Kamada–Kawai with very large scale to force spacing
        pos = nx.kamada_kawai_layout(nx_graph, scale=30.0)

        # Make the window SMALL but readable
        plt.figure(figsize=(8, 8), dpi=100)

        nx.draw_networkx_nodes(nx_graph, pos, node_size=100, alpha=0.9)
        nx.draw_networkx_edges(nx_graph, pos, width=0.4, alpha=0.4)

        # Small labels for 3-letter codes
        labels = {n: str(n) for n in nx_graph.nodes()}
        nx.draw_networkx_labels(nx_graph, pos, labels=labels, font_size=6)

        plt.axis("off")
        plt.tight_layout()
        plt.show()

    def __hash__(self) -> int:
        return hash(
            (
                frozenset(self._nodes),
                frozenset(self._edges),
                frozenset(self._weights.items()),
            )
        )
