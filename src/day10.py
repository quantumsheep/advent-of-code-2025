from dataclasses import dataclass, field
import functools
import time
from typing import Any, Generator
from collections import deque
from utils.input import read_day_input


@dataclass(kw_only=True)
class MachineDescription:
    target_indicators: list[bool] = field(default_factory=list)
    target_joltage: list[int] = field(default_factory=list)
    buttons: list[list[int]] = field(default_factory=list)

    def __str__(self) -> str:
        buttons_str = ", ".join(
            "[" + ", ".join(str(idx) for idx in button) + "]" for button in self.buttons
        )
        indicators_str = "".join("#" if ind else "." for ind in self.target_indicators)
        joltage_str = ", ".join(str(jol) for jol in self.target_joltage)
        return f"Indicators: [{indicators_str}], Target Joltage: {{{joltage_str}}}, Buttons: [{buttons_str}]"


@dataclass(kw_only=True)
class MachineState:
    description: MachineDescription
    indicators: list[bool] = field(default_factory=list)

    @functools.cache
    def states(self) -> Generator["MachineState", None, None]:
        for button in self.description.buttons:
            new_indicators = self.indicators.copy()

            for index in button:
                new_indicators[index] = not new_indicators[index]

            new_state = MachineState(
                description=self.description,
                indicators=new_indicators,
            )
            yield new_state

    def solve(self) -> int:
        visited: set[MachineState] = set()
        queue: list[tuple[MachineState, int]] = []
        queue.append((self, 0))

        while queue:
            current_state, presses = queue.pop(0)

            if current_state.indicators == self.description.target_indicators:
                return presses

            visited.add(current_state)

            for next_state in current_state.states():
                if next_state in visited:
                    continue

                queue.append((next_state, presses + 1))

        return -1  # Unsolvable

    def __hash__(self) -> int:
        return hash(tuple(self.indicators))

    def __str__(self) -> str:
        indicators = "".join("#" if ind else "." for ind in self.indicators)
        return f"[{indicators}]"


@dataclass(eq=False, kw_only=True)
class MachineStateJoltage:
    description: MachineDescription
    joltage: list[int] = field(default_factory=list)

    @functools.cache
    def states(self) -> Generator["MachineStateJoltage", None, None]:
        for button in self.description.buttons:
            new_joltage = self.joltage.copy()

            has_joltage_overflow = False
            for index in button:
                new_joltage[index] += 1

                if new_joltage[index] > self.description.target_joltage[index]:
                    has_joltage_overflow = True
                    break

            if has_joltage_overflow:
                continue

            new_state = MachineStateJoltage(
                description=self.description,
                joltage=new_joltage,
            )

            yield new_state

    @functools.cache
    def solve(self, max_depth=-1) -> int:
        visited: set[MachineStateJoltage] = set()
        queue: deque[tuple[MachineStateJoltage, int]] = deque()
        queue.append((self, 0))

        while queue:
            current_state, presses = queue.popleft()

            if current_state.joltage == self.description.target_joltage:
                return presses

            visited.add(current_state)

            for next_state in current_state.states():
                if next_state in visited:
                    continue

                queue.append((next_state, presses + 1))

            # Sort queue by target proximity
            queue = deque(
                sorted(
                    queue,
                    key=lambda item: sum(
                        abs(item[0].joltage[i] - self.description.target_joltage[i])
                        for i in range(len(self.description.target_joltage))
                    ),
                )
            )

        return -1  # Unsolvable

    def __hash__(self) -> int:
        return hash(tuple(self.joltage))

    def __str__(self) -> str:
        joltage = ", ".join(str(jol) for jol in self.joltage)
        return f"{{{joltage}}}"


def part1() -> Any:
    lines = read_day_input(10).splitlines()

    descriptions: list[MachineDescription] = []

    for line in lines:
        manual = line.split()

        target_indicators = [indicator == "#" for indicator in manual.pop(0)[1:-1]]
        joltage = list(map(int, manual.pop(-1)[1:-1].split(",")))
        buttons = list(
            map(
                lambda btn: list(map(int, btn[1:-1].split(","))),
                manual,
            )
        )

        description = MachineDescription(
            target_indicators=target_indicators,
            buttons=buttons,
            target_joltage=joltage,
        )

        descriptions.append(description)

    total_button_presses = 0

    for description in descriptions:
        button_presses = 0

        initial_state = MachineState(
            description=description,
            indicators=[False] * len(description.target_indicators),
        )

        button_presses = initial_state.solve()

        total_button_presses += button_presses

    return total_button_presses


def part2() -> Any:
    lines = read_day_input(10).splitlines()

    descriptions: list[MachineDescription] = []

    for line in lines:
        manual = line.split()

        target_indicators = [indicator == "#" for indicator in manual.pop(0)[1:-1]]
        target_joltage = list(map(int, manual.pop(-1)[1:-1].split(",")))
        buttons = list(
            map(
                lambda btn: list(map(int, btn[1:-1].split(","))),
                manual,
            )
        )

        description = MachineDescription(
            target_indicators=target_indicators,
            target_joltage=target_joltage,
            buttons=buttons,
        )

        descriptions.append(description)

    total_button_presses = 0

    for description in descriptions:
        button_presses = 0

        initial_state = MachineStateJoltage(
            description=description,
            joltage=[0] * len(description.target_joltage),
        )

        button_presses = initial_state.solve()
        print(f"Button presses for machine: {button_presses}")

        total_button_presses += button_presses

    return total_button_presses


if __name__ == "__main__":
    before = time.time()
    part1_result = part1()
    after = time.time()
    print(f"Part 1: {part1_result} (took {(after - before) * 1000:.2f}ms)")

    before = time.time()
    part2_result = part2()
    after = time.time()
    print(f"Part 2: {part2_result} (took {(after - before) * 1000:.2f}ms)")
