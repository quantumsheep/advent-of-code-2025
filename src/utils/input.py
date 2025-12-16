def read_day_input(day: int, part: int | None = None) -> str:
    filename = f"inputs/day{day}"
    if part is not None:
        filename += f"_{part}"
    filename += ".txt"

    with open(filename) as f:
        return f.read()
