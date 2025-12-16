from typing import TypeVar


T = TypeVar("T")


def uniques(items: list[T]) -> list[T]:
    unique_items: list[T] = []
    seen = set()

    for item in items:
        if item not in seen:
            unique_items.append(item)
            seen.add(item)

    return unique_items
