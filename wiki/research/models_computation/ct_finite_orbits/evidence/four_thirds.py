"""Exact finite author checks of the all-integer 4/3 graph and three-CT lift.

Run from the repository root with Python 3.11+:
    python wiki/research/models_computation/ct_finite_orbits/evidence/four_thirds.py
Standard library only; exact integer arithmetic; runtime below one minute.
The finite input ranges and sample-component cap are explicit below. Exceeding
the cap fails; no termination claim is inferred for untested inputs. Run with
ordinary or optimized Python. These are author checks, not independent review.
"""

from dataclasses import dataclass


def require(condition: bool, message: str) -> None:
    """Fail identically in ordinary and optimized Python."""
    if not condition:
        raise RuntimeError(message)


@dataclass(frozen=True)
class ProgressionMap:
    r: int
    d: int
    s: int
    e: int

    def neighbors(self, x: int) -> set[int]:
        result = set()
        if (x - self.r) % self.d == 0:
            result.add(self.s + self.e * ((x - self.r) // self.d))
        if (x - self.s) % self.e == 0:
            result.add(self.r + self.d * ((x - self.s) // self.e))
        return result

    def lift(self):
        return ProgressionMap(2 * self.r, 2 * self.d, 1 + 2 * self.s, 2 * self.e)

    def transpose(self, x: int) -> int:
        neighbors = self.neighbors(x)
        require(len(neighbors) <= 1, "Letter has two images.")
        return next(iter(neighbors), x)


H = ProgressionMap(0, 3, 0, 4)
F = ProgressionMap(2, 3, 3, 4)
F0 = ProgressionMap(1, 3, 1, 4)
J = ProgressionMap(0, 2, 1, 2)
LETTERS = (J, H.lift(), F.lift())
require(
    LETTERS
    == (
        ProgressionMap(0, 2, 1, 2),
        ProgressionMap(0, 6, 1, 8),
        ProgressionMap(4, 6, 7, 8),
    ),
    "Lifted letters differ from the three CTs.",
)


def forward(x: int):
    residue = x % 3
    if residue == 0:
        return 4 * x // 3
    if residue == 2:
        return (4 * x + 1) // 3
    return None


def backward(x: int):
    residue = x % 4
    if residue == 0:
        return 3 * x // 4
    if residue == 3:
        return (3 * x - 1) // 4
    return None


def graph_neighbors(x: int) -> set[int]:
    return H.neighbors(x) | F.neighbors(x)


def orbit(start: int, neighbors, cap: int = 10000) -> set[int]:
    reached = {start}
    todo = [start]
    while todo:
        point = todo.pop()
        for image in neighbors(point):
            if image not in reached:
                reached.add(image)
                todo.append(image)
                require(
                    len(reached) < cap,
                    "Sample did not terminate within the explicit cap.",
                )
    return reached


def group_neighbors(x: int) -> set[int]:
    return {letter.transpose(x) for letter in LETTERS}


def main() -> None:
    for x in range(-10000, 10001):
        expected = {y for y in (forward(x), backward(x)) if y is not None}
        require(graph_neighbors(x) == expected, "Graph differs from the 4/3 maps.")
        require(
            graph_neighbors(-1 - x) == {-1 - y for y in graph_neighbors(x)},
            "Graph is not symmetric under x -> -1 - x.",
        )
        require(
            graph_neighbors(x - 1) == {y - 1 for y in H.neighbors(x) | F0.neighbors(x)},
            "Shifted graph differs from H and F0.",
        )
        lifted = {letter.transpose(z) // 2 for z in (2 * x, 2 * x + 1) for letter in LETTERS}
        require(lifted == expected | {x}, "Lift differs from the graph quotient.")
        for z in (2 * x, 2 * x + 1):
            for letter in LETTERS:
                require(
                    letter.transpose(letter.transpose(z)) == z,
                    "Letter is not an involution.",
                )
        if x > 0:
            require(
                forward(x) is None or forward(x) > x, "Forward map does not increase."
            )
            require(
                backward(x) is None or 0 < backward(x) < x,
                "Backward map does not decrease.",
            )
    require(graph_neighbors(0) == {0}, "0 is not isolated.")
    require(graph_neighbors(-1) == {-1}, "-1 is not isolated.")
    published = [6, 8, 11, 15, 20, 27, 36, 48, 64]
    require(
        [forward(x) for x in published] == [*published[1:], None],
        "Published orbit differs.",
    )
    largest = 0
    checked = 0
    for start in range(-100, 101):
        component = orbit(start, graph_neighbors)
        lifted_orbit = orbit(2 * start, group_neighbors)
        expected = {z for x in component for z in (2 * x, 2 * x + 1)}
        require(lifted_orbit == expected, "Lifted orbit differs from the component.")
        largest = max(largest, len(component))
        checked += 1
    print(
        f"PASS: 20001 signed formula, symmetry and parity-quotient inputs; "
        f"{checked} full sample components and lifted orbits "
        f"(largest payload component {largest})."
    )


if __name__ == "__main__":
    main()
