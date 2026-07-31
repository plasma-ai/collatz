#!/usr/bin/env python3
"""Independent exact-integer attack on M1's 32-cell carrier census.

The reproduction leg advances true (D,H,C) recurrence states and computes
canonical representatives by repeated modular halving.  It deliberately does
not import or execute the author's residue-table implementation.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction


PIN = "2d1cc5fb0cc519c6d2e9255f3ddc9534e8764e50"


class VerificationFailure(AssertionError):
    """A red-capable harness leg rejected the tested statement."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationFailure(message)


def divide_by_two_mod_odd(value: int, modulus: int, times: int) -> int:
    """Divide a residue by 2^times modulo an odd modulus, without inversion."""
    require(modulus > 1 and modulus & 1, "modulus must be odd and > 1")
    require(times >= 0, "negative halving count")
    residue = value % modulus
    for _ in range(times):
        if residue & 1:
            residue += modulus
        residue //= 2
        require(0 <= residue < modulus, "modular halving left canonical range")
    return residue


def canonical_b(C: int, D: int, H: int) -> int:
    modulus = 3**D
    b = divide_by_two_mod_odd(C, modulus, H)
    require(0 < b < modulus, f"noncanonical b={b} modulo {modulus}")
    return b


@dataclass(frozen=True)
class State:
    D: int
    H: int
    C: int
    d: int
    b: int
    word: tuple[int, ...]


def initial_state(d0: int, d1: int) -> State:
    """The filed recurrence after the first two depth letters."""
    D = d0
    H = 1 + d1
    C = 1
    return State(D, H, C, d1, canonical_b(C, D, H), (d0, d1))


def advance_true(state: State, d_next: int) -> State:
    """Advance D,H,C first, then recompute b from its definition."""
    require(d_next in (1, 2), "depth outside the filed alphabet")
    D = state.D + state.d
    H = state.H + 1 + d_next
    C = 3**state.d * state.C + (1 << state.H)
    return State(D, H, C, d_next, canonical_b(C, D, H), state.word + (d_next,))


LABEL_FROM_BITS = {
    (1, 1): "both",
    (1, 0): "only-1",
    (0, 1): "only-2",
    (0, 0): "dead",
}


EXPECTED_BLOCKS = {
    (1, 0): {
        "both": (1, 11),
        "only-1": (3, 9),
        "only-2": (7, 13),
        "dead": (5, 15),
    },
    (1, 1): {
        "both": (7, 9),
        "only-1": (1, 15),
        "only-2": (11, 13),
        "dead": (3, 5),
    },
    (2, 0): {
        "both": (9, 11),
        "only-1": (1, 3),
        "only-2": (13, 15),
        "dead": (5, 7),
    },
    (2, 1): {
        "both": (3, 13),
        "only-1": (5, 11),
        "only-2": (9, 15),
        "dead": (1, 7),
    },
}


def expected_cell_labels(mutation: str) -> dict[tuple[int, int, int], str]:
    labels: dict[tuple[int, int, int], str] = {}
    for (d, parity), groups in EXPECTED_BLOCKS.items():
        for label, residues in groups.items():
            for residue in residues:
                labels[(d, parity, residue)] = label
    require(len(labels) == 32, "expected table does not have 32 cells")
    if mutation == "flip-cell":
        labels[(1, 0, 1)] = "only-1"
    return labels


def collect_true_witnesses(max_word_length: int) -> dict[tuple[int, int, int], State]:
    """Find actual recurrence states for every odd mod-4 source cell."""
    require(max_word_length >= 2, "word bound must be at least 2")
    frontier = [initial_state(a, b) for a in (1, 2) for b in (1, 2)]
    witnesses: dict[tuple[int, int, int], State] = {}
    for source_length in range(2, max_word_length + 1):
        for state in frontier:
            if state.b & 1:
                D_next = state.D + state.d
                key = (state.d, D_next % 4, state.b % 16)
                witnesses.setdefault(key, state)
        if source_length < max_word_length:
            frontier = [
                advance_true(state, d_next)
                for state in frontier
                for d_next in (1, 2)
            ]
    expected_keys = {
        (d, phase, b)
        for d in (1, 2)
        for phase in range(4)
        for b in range(1, 16, 2)
    }
    missing = sorted(expected_keys - witnesses.keys())
    require(
        witnesses.keys() == expected_keys,
        f"true-word search realized {len(witnesses)}/64 odd cells; missing={missing}",
    )
    return witnesses


def direct_true_state_census(
    witnesses: dict[tuple[int, int, int], State],
) -> tuple[dict[tuple[int, int, int], tuple[int, int]], int]:
    """Step both choices from actual states and return their parity pairs."""
    outputs: dict[tuple[int, int, int], tuple[int, int]] = {}
    transition_checks = 0
    for key, state in sorted(witnesses.items()):
        bits = tuple(advance_true(state, d_next).b & 1 for d_next in (1, 2))
        require(bits in LABEL_FROM_BITS, f"non-bit output at {key}: {bits}")
        outputs[key] = bits
        transition_checks += 2
    return outputs, transition_checks


def correction_by_bounded_scan(A: int, P: int, exponent: int) -> int:
    """Find the unique small correction by a finite scan, not inversion."""
    hits = [j for j in range(1 << exponent) if (A + j * P) % (1 << exponent) == 0]
    require(len(hits) == 1, f"correction not unique: A={A}, P={P}, e={exponent}")
    return hits[0]


def abstract_projection(
    mutation: str,
) -> dict[tuple[int, int, int], tuple[int, int]]:
    """Enumerate the algebraic mod-4 carrier and project it to source cells."""
    outputs: dict[tuple[int, int, int], tuple[int, int]] = {}
    for d in (1, 2):
        for phase in range(4):
            D_representative = 4 if phase == 0 else phase
            P = 3**D_representative
            for b in range(1, 16, 2):
                bits: list[int] = []
                for d_next in (1, 2):
                    exponent = 1 + d_next
                    A = 3**d * b + 1
                    j = correction_by_bounded_scan(A, P, exponent)
                    quotient, remainder = divmod(A + j * P, 1 << exponent)
                    require(remainder == 0, "bounded correction did not divide")
                    bit = quotient & 1
                    if (
                        mutation == "phase-dependent"
                        and (d, phase, b, d_next) == (1, 2, 1, 2)
                    ):
                        bit ^= 1
                    bits.append(bit)
                outputs[(d, phase, b)] = (bits[0], bits[1])
    require(len(outputs) == 64, "abstract projection does not have 64 source cells")
    return outputs


def project_and_grade(
    phase_outputs: dict[tuple[int, int, int], tuple[int, int]],
    expected_labels: dict[tuple[int, int, int], str],
) -> tuple[
    dict[tuple[int, int], dict[str, tuple[int, ...]]],
    Counter[int],
    Counter[int],
]:
    """Check mod-4-to-mod-2 collapse and the page's table cell by cell."""
    table: dict[tuple[int, int], dict[str, tuple[int, ...]]] = {}
    offspring: Counter[int] = Counter()
    admits: Counter[int] = Counter()
    for d in (1, 2):
        for parity in (0, 1):
            grouped: defaultdict[str, list[int]] = defaultdict(list)
            for b in range(1, 16, 2):
                lower = phase_outputs[(d, parity, b)]
                upper = phase_outputs[(d, parity + 2, b)]
                require(
                    lower == upper,
                    "mod-4 phase failed to collapse at "
                    f"(d,D parity,b)=({d},{parity},{b}): {lower} != {upper}",
                )
                label = LABEL_FROM_BITS[lower]
                require(
                    label == expected_labels[(d, parity, b)],
                    f"cell {(d, parity, b)} is {label}, expected "
                    f"{expected_labels[(d, parity, b)]}",
                )
                grouped[label].append(b)
                count = lower[0] + lower[1]
                offspring[count] += 1
                admits[1] += lower[0]
                admits[2] += lower[1]
            normalized = {
                label: tuple(grouped[label])
                for label in ("both", "only-1", "only-2", "dead")
            }
            require(
                all(len(values) == 2 for values in normalized.values()),
                f"block {(d, parity)} does not split [2,2,2,2]: {normalized}",
            )
            table[(d, parity)] = normalized
    return table, offspring, admits


def exhibit_dynamical_non_entailment(
    phase_outputs: dict[tuple[int, int, int], tuple[int, int]],
) -> None:
    """Build opposite dynamics with exactly the same one-hop source census.

    M1 records which labels are allowed at each source cell, but it records no
    destination map.  Consequently different destination completions preserve
    every claimed census statistic.
    """
    cells = sorted(
        (d, phase, b)
        for d in (1, 2)
        for phase in range(4)
        for b in range(1, 16, 2)
    )
    allowed: dict[tuple[int, int, int], tuple[int, ...]] = {}
    for cell in cells:
        d, phase, b = cell
        bits = phase_outputs[(d, phase, b)]
        allowed[cell] = tuple(letter for letter, bit in zip((1, 2), bits) if bit)

    # A d'=2 edge advances the conductor phase by 2 mod 4.  The two-cycle
    # therefore respects even the phase-resolved coordinate update, not merely
    # the page's mod-2 projection.
    live0 = (2, 0, 9)
    live2 = (2, 2, 9)
    require(allowed[live0] == (1, 2), f"chosen live cell is not both: {allowed[live0]}")
    require(allowed[live2] == (1, 2), f"chosen live cell is not both: {allowed[live2]}")

    def structural_dead_destination(
        cell: tuple[int, int, int], letter: int
    ) -> tuple[int, int, int]:
        _old_d, phase, _old_b = cell
        destination_phase = (phase + letter) % 4
        dead_b = EXPECTED_BLOCKS[(letter, destination_phase % 2)]["dead"][0]
        destination = (letter, destination_phase, dead_b)
        require(
            allowed[destination] == (),
            f"chosen structural target is not dead: {destination}",
        )
        return destination

    # Completion S: all unspecified allowed edges may go to a structurally
    # compatible dead cell, while the depth-2 edges at live0/live2 form a
    # two-cycle.  Its word 2,2,... survives forever and has depth-2 density one
    # at every horizon.
    survival_destinations = {
        (cell, letter): (
            live2
            if (cell, letter) == (live0, 2)
            else live0
            if (cell, letter) == (live2, 2)
            else structural_dead_destination(cell, letter)
        )
        for cell in cells
        for letter in allowed[cell]
    }
    state = live0
    for horizon in range(1, 65):
        require(2 in allowed[state], f"survival completion died at {horizon}")
        state = survival_destinations[(state, 2)]
        expected = live2 if horizon & 1 else live0
        require(state == expected, f"survival cycle failed at {horizon}")

    # Completion E: every allowed edge goes to a compatible dead cell; every
    # path therefore has length at most one, even though all source admission
    # sets and their 8/16/8, mean-one, and 16/16 statistics are unchanged.
    extinction_destinations = {
        (cell, letter): structural_dead_destination(cell, letter)
        for cell in cells
        for letter in allowed[cell]
    }
    require(
        all(
            not allowed[extinction_destinations[(cell, letter)]]
            for cell in cells
            for letter in allowed[cell]
        ),
        "extinction completion has a path of length two",
    )
    print(
        "CONSEQUENCE NON-ENTAILMENT: the same 64 phase-resolved / 32 "
        "projected allowed-letter sets admit both a depth-2 two-cycle "
        "(checked 64 horizons, density 1) and a completion in which every "
        "path dies after at most one edge"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-word-length", type=int, required=True)
    parser.add_argument(
        "--mutation",
        choices=("none", "flip-cell", "phase-dependent"),
        default="none",
    )
    args = parser.parse_args()

    print(f"M1 independent carrier census at pin {PIN}")
    print(f"bounded exhaustive depth-word length: {args.max_word_length}")
    print(f"mutation: {args.mutation}")

    witnesses = collect_true_witnesses(args.max_word_length)
    true_outputs, transition_checks = direct_true_state_census(witnesses)
    projected_outputs = abstract_projection(args.mutation)
    require(
        true_outputs == projected_outputs,
        "true recurrence observations disagree with the algebraic projection",
    )

    expected = expected_cell_labels(args.mutation)
    table, offspring, admits = project_and_grade(true_outputs, expected)
    require(offspring == Counter({1: 16, 0: 8, 2: 8}), f"offspring={offspring}")
    require(admits == Counter({1: 16, 2: 16}), f"admissibility={admits}")
    mean = Fraction(sum(k * v for k, v in offspring.items()), 32)
    require(mean == 1, f"mean offspring is {mean}, not 1")
    exhibit_dynamical_non_entailment(true_outputs)

    for key in sorted(table):
        print(f"block {key}: {table[key]}")
    example_key = (1, 2, 1)
    example = witnesses[example_key]
    print(
        "phase witness "
        f"{example_key}: word={example.word}, D={example.D}, H={example.H}, "
        f"C={example.C}, b={example.b}, outputs={true_outputs[example_key]}"
    )
    print(
        f"CENSUS PASS: 64 actual source cells, {transition_checks} true transitions, "
        f"32 projected cells, offspring={dict(sorted(offspring.items()))}, "
        f"mean={mean}, admits={dict(sorted(admits.items()))}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
