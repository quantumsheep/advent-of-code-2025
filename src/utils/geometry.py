from dataclasses import dataclass, field
import math
from typing import Generator

Point = tuple[float, float]
Line = tuple[Point, Point]


@dataclass(kw_only=True)
class Geometry:
    points: list[Point] = field(default_factory=list)

    def add_point(self, point: Point) -> None:
        self.points.append(point)

    def lines(self) -> Generator[Line, None, None]:
        for i in range(len(self.points) - 1):
            yield (self.points[i], self.points[i + 1])
        yield (self.points[-1], self.points[0])  # Closing line

    def area(self) -> float:
        n = len(self.points)
        if n < 3:
            return 0.0

        area = 0.0

        for i in range(n):
            x1, y1 = self.points[i]
            x2, y2 = self.points[(i + 1) % n]  # wrap-around closes the polygon
            area += x1 * y2 - x2 * y1

        return abs(area) / 2.0

    def compacted(self) -> "CompactedGeometry":
        compacted_geometry = CompactedGeometry()
        if not self.points:
            return compacted_geometry

        sorted_unique_points_x = sorted(set(self.points), key=lambda p: p[0])
        sorted_unique_points_y = sorted(set(self.points), key=lambda p: p[1])

        for index, point in enumerate(sorted_unique_points_x):
            if point[0] not in compacted_geometry._compacted_xs_map:
                compacted_geometry._compacted_xs_map[point[0]] = index

        for index, point in enumerate(sorted_unique_points_y):
            if point[1] not in compacted_geometry._compacted_ys_map:
                compacted_geometry._compacted_ys_map[point[1]] = index

        for point in self.points:
            compacted_x = compacted_geometry._compacted_xs_map[point[0]]
            compacted_y = compacted_geometry._compacted_ys_map[point[1]]

            compacted_geometry.add_point((compacted_x, compacted_y))
            compacted_geometry._reverse_compacted_xs_map[compacted_x] = point[0]
            compacted_geometry._reverse_compacted_ys_map[compacted_y] = point[1]

        return compacted_geometry

    @staticmethod
    def is_point_on_segment(p: Point, line: Line, eps: float = 1e-9) -> bool:
        """Return True if point p lies on the line segment ab (inclusive)."""
        x, y = p
        x1, y1 = line[0]
        x2, y2 = line[1]

        # Check colinearity using cross product
        cross = (x - x1) * (y2 - y1) - (y - y1) * (x2 - x1)
        if abs(cross) > eps:
            return False

        # Check within bounding box using dot product
        dot = (x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)
        if dot < -eps:
            return False

        sq_len = (x2 - x1) ** 2 + (y2 - y1) ** 2
        if dot - sq_len > eps:
            return False

        return True

    @staticmethod
    def do_segments_properly_intersect(a: Line, b: Line, eps: float = 1e-9) -> bool:
        """
        True if segments a and b cross each other in their interiors.
        Touching only at endpoints or lying on top of each other is NOT counted.
        """
        (x1, y1), (x2, y2) = a
        (x3, y3), (x4, y4) = b

        def orient(px, py, qx, qy, rx, ry) -> float:
            return (qx - px) * (ry - py) - (qy - py) * (rx - px)

        o1 = orient(x1, y1, x2, y2, x3, y3)
        o2 = orient(x1, y1, x2, y2, x4, y4)
        o3 = orient(x3, y3, x4, y4, x1, y1)
        o4 = orient(x3, y3, x4, y4, x2, y2)

        if o1 * o2 < -eps and o3 * o4 < -eps:
            return True

        return False

    def is_point_inside(self, point: Point) -> bool:
        x, y = point

        # If it's on any edge, count as inside.
        for line in self.lines():
            if Geometry.is_point_on_segment(point, line):
                return True

        # Ray casting
        intersections = 0
        x0, y0 = x, y

        for line_start, line_end in self.lines():
            x1, y1 = line_start
            x2, y2 = line_end

            if y1 > y2:
                x1, y1, x2, y2 = x2, y2, x1, y1

            y_ray = y0

            if y_ray == y1 or y_ray == y2:
                y_ray += 1e-9

            if y_ray < y1 or y_ray > y2:
                continue

            if x1 == x2:
                intersect_x = x1
            else:
                slope = (y2 - y1) / (x2 - x1)
                intersect_x = x1 + (y_ray - y1) / slope

            if intersect_x > x0:
                intersections += 1

        return intersections % 2 == 1

    def __str__(self, lines: bool = False, filling: bool = False) -> str:
        rows: list[list[str]] = []

        min_x = math.floor(min(p[0] for p in self.points)) - 2
        max_x = math.ceil(max(p[0] for p in self.points)) + 2
        min_y = math.floor(min(p[1] for p in self.points)) - 1
        max_y = math.ceil(max(p[1] for p in self.points)) + 1

        width = max_x - min_x + 1
        height = max_y - min_y + 1

        # Initialize empty grid
        for _ in range(height):
            rows.append(["."] * width)

        # Fill in points with 'X'
        for point in self.points:
            x = int(point[0]) - min_x
            y = int(point[1]) - min_y

            rows[y][x] = "X"

        # Fill in lines with '#'
        if lines:
            for start, end in self.lines():
                x1 = int(start[0]) - min_x
                y1 = int(start[1]) - min_y
                x2 = int(end[0]) - min_x
                y2 = int(end[1]) - min_y

                dx = x2 - x1
                dy = y2 - y1
                steps = max(abs(dx), abs(dy))

                if steps == 0:
                    continue

                x_inc = dx / steps
                y_inc = dy / steps

                x = x1
                y = y1
                for _ in range(steps + 1):
                    if rows[int(round(y))][int(round(x))] == ".":
                        rows[int(round(y))][int(round(x))] = "#"
                    x += x_inc
                    y += y_inc

        # Fill in interior with '%'
        if filling:
            for y in range(height):
                for x in range(width):
                    if rows[y][x] == ".":
                        real_x = x + min_x
                        real_y = y + min_y
                        if self.is_point_inside((real_x, real_y)):
                            rows[y][x] = "%"

        return "\n".join("".join(row) for row in rows)

    def contains(self, other: "Geometry", allow_on_boundaries: bool = True) -> bool:
        # Empty geometry
        if not other.points:
            return True

        # A container polygon must have area
        if len(self.points) <= 2:
            return False

        # 1) Check all vertices of `other` are inside (or on boundary)
        for p in other.points:
            inside = self.is_point_inside(p)
            if not inside:
                return False

            if not allow_on_boundaries:
                # If strict, reject points lying on boundary
                for edge in self.lines():
                    if Geometry.is_point_on_segment(p, edge):
                        return False

        # 2) Check that no edge of `other` properly crosses the boundary of `self`
        for edge_other in other.lines():
            for edge_self in self.lines():
                # If they properly intersect (cross), containment fails
                if self.do_segments_properly_intersect(edge_other, edge_self):
                    return False

                if not allow_on_boundaries:
                    # In strict mode, also disallow edges touching the boundary
                    # (endpoints or overlapping)
                    a1, a2 = edge_other
                    if Geometry.is_point_on_segment(
                        a1, edge_self
                    ) or Geometry.is_point_on_segment(a2, edge_self):
                        return False

        return True


@dataclass(kw_only=True)
class CompactedGeometry(Geometry):
    _compacted_xs_map: dict[float, int] = field(default_factory=dict)
    _compacted_ys_map: dict[float, int] = field(default_factory=dict)

    _reverse_compacted_xs_map: dict[int, float] = field(default_factory=dict)
    _reverse_compacted_ys_map: dict[int, float] = field(default_factory=dict)

    def original_point(self, compacted_point: Point) -> Point:
        original_x = self._reverse_compacted_xs_map[int(compacted_point[0])]
        original_y = self._reverse_compacted_ys_map[int(compacted_point[1])]
        return (original_x, original_y)

    def uncompact(self) -> Geometry:
        original_geometry = Geometry()
        for point in self.points:
            original_point = self.original_point(point)
            original_geometry.add_point(original_point)
        return original_geometry
