from dataclasses import dataclass
from typing import Callable, Generator, Generic, TypeVar, overload

Position = tuple[int, int]

GridCellT = TypeVar("GridCellT")


GRID_STRAIGHT_DIRECTIONS = [
    (0, 1),  # Right
    (1, 0),  # Down
    (0, -1),  # Left
    (-1, 0),  # Up
]

GRID_DIAGONALS_DIRECTIONS = [
    (1, 1),  # Down-Right
    (1, -1),  # Down-Left
    (-1, 1),  # Up-Right
    (-1, -1),  # Up-Left
]

GRID_DIRECTIONS = GRID_STRAIGHT_DIRECTIONS + GRID_DIAGONALS_DIRECTIONS


@dataclass(kw_only=True, slots=True)
class Grid(Generic[GridCellT]):
    _values: list[list[GridCellT]]
    _buckets: dict[GridCellT, set[Position]]
    height: int
    width: int

    @overload
    @staticmethod
    def from_raw(raw: str) -> "Grid[str]": ...

    @overload
    @staticmethod
    def from_raw(
        raw: str,
        cast: Callable[[str], GridCellT],
    ) -> "Grid[GridCellT]": ...

    @staticmethod
    def from_raw(
        raw: str,
        cast: Callable[[str], GridCellT] | None = None,
    ) -> "Grid[GridCellT] | Grid[str]":
        cast_func: Callable[[str], GridCellT] = cast or (lambda x: x)  # type: ignore

        values: list[list[GridCellT]] = []
        buckets: dict[GridCellT, set[Position]] = {}

        for line in raw.splitlines():
            row: list[GridCellT] = []

            for ch in line:
                cell_value = cast_func(ch)

                if cell_value not in buckets:
                    buckets[cell_value] = set()
                buckets[cell_value].add((len(values), len(row)))

                row.append(cell_value)

            values.append(row)

        return Grid(
            _values=values,
            _buckets=buckets,
            height=len(values),
            width=len(values[0]) if len(values) > 0 else 0,
        )

    @staticmethod
    def from_size(
        height: int,
        width: int,
        fill_value: GridCellT,
    ) -> "Grid[GridCellT]":
        values: list[list[GridCellT]] = []
        buckets: dict[GridCellT, set[Position]] = {fill_value: set()}

        for y in range(height):
            row: list[GridCellT] = []

            for x in range(width):
                row.append(fill_value)
                buckets[fill_value].add((y, x))

            values.append(row)

        return Grid(
            _values=values,
            _buckets=buckets,
            height=height,
            width=width,
        )

    def is_out_of_bounds(self, position: Position) -> bool:
        y, x = position
        return y < 0 or y >= self.height or x < 0 or x >= self.width

    def rows(self) -> Generator[tuple[int, list[GridCellT]], None, None]:
        for y, row in enumerate(self._values):
            yield y, row

    def cells(self) -> Generator[tuple[Position, GridCellT], None, None]:
        for y in range(self.height):
            for x in range(self.width):
                yield (y, x), self._values[y][x]

    def cells_with_value(self, value: GridCellT) -> Generator[Position, None, None]:
        if value not in self._buckets:
            return

        bucket = self._buckets[value].copy()

        for position in bucket:
            yield position

    def clone(self) -> "Grid[GridCellT]":
        return Grid(
            _values=[row.copy() for row in self._values],
            _buckets={k: v.copy() for k, v in self._buckets.items()},
            height=self.height,
            width=self.width,
        )

    @overload
    def __getitem__(self, key: int) -> list[GridCellT]: ...

    @overload
    def __getitem__(self, key: Position) -> GridCellT: ...

    def __getitem__(self, key: Position | int) -> GridCellT | list[GridCellT]:
        if isinstance(key, int):
            return self._values[key]

        y, x = key
        return self._values[y][x]

    def __setitem__(self, key: Position, value: GridCellT) -> None:
        y, x = key

        previous_value = self._values[y][x]

        if previous_value == value:
            return

        self._values[y][x] = value

        self._buckets[previous_value].remove((y, x))
        if value not in self._buckets:
            self._buckets[value] = set()
        self._buckets[value].add((y, x))

    def __str__(self) -> str:
        rows: list[str] = []
        for row in self._values:
            rows.append("".join(str(cell) for cell in row))
        return "\n".join(rows)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Grid):
            return False

        if self.height != other.height or self.width != other.width:
            return False

        for y in range(self.height):
            for x in range(self.width):
                if self._values[y][x] != other._values[y][x]:
                    return False

        return True
