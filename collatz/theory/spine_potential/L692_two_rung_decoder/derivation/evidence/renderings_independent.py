#!/usr/bin/env python3
"""Independent exact checks for the 61.5 two-rung decoder.

This driver deliberately does not import ``main.py`` and does not enumerate
fibers by the lift formula used there.  It maps every seed residue directly to
its pair of positioned residues, groups the resulting readings, and checks the
claimed partition.  It also reconstructs finite parity words independently
from the cylinder congruence and checks the eventually-one witness by exact
rational iteration.

The optional positional argument is the JSON output path.  It defaults beside
this script.  Every printed PASS/FAIL row contributes to the exit status.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path


FRESH_HEIGHTS = (6, 7, 9, 11, 14, 17)
WORD_LENGTHS = tuple(range(1, 13))
WITNESS_HEIGHTS = (6, 11, 17)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("output") / "independent.json",
    )
    return parser.parse_args()


def direct_residue(seed: int, A: int, K: int) -> int:
    """The positioned residue, evaluated directly from its definition."""
    modulus = 2**A
    conductor = abs(modulus - 3**K)
    numerator = (conductor * (seed % modulus)) % modulus
    return numerator % conductor


def direct_pair_partition(A: int) -> dict[tuple[int, int], list[int]]:
    """Group all residues modulo 2^A without using a fiber formula."""
    groups: dict[tuple[int, int], list[int]] = {}
    for seed in range(2**A):
        reading = (direct_residue(seed, 4, 3), direct_residue(seed, A, 1))
        groups.setdefault(reading, []).append(seed)
    return groups


def cylinder_seed(word: tuple[int, ...]) -> int:
    """Unique residue modulo 2^N realizing a finite parity word."""
    C = 0
    O = 0
    for k, bit in enumerate(word):
        C = (3 if bit else 1) * C + bit * 2**k
        O += bit
    modulus = 2 ** len(word)
    return (-C * pow(3**O, -1, modulus)) % modulus


def rational_shortcut(x: Fraction) -> Fraction:
    """One shortcut step, with parity read in Z_2 from an odd denominator."""
    assert x.denominator % 2 == 1
    bit = x.numerator % 2
    return (3 * x + 1) / 2 if bit else x / 2


def rational_word(x: Fraction, N: int) -> tuple[int, ...]:
    out = []
    for _ in range(N):
        out.append(x.numerator % 2)
        x = rational_shortcut(x)
    return tuple(out)


def eventually_one_seed(prefix: tuple[int, ...]) -> Fraction:
    """Solve exactly for the seed whose state after the prefix is -1."""
    C = 0
    O = 0
    for k, bit in enumerate(prefix):
        C = (3 if bit else 1) * C + bit * 2**k
        O += bit
    return Fraction(-(2 ** len(prefix) + C), 3**O)


def period_depth(period: tuple[int, ...], phase: int) -> int | None:
    """Run depth for a periodic word; None represents top."""
    if all(period):
        return None
    d = 0
    while period[(phase + d) % len(period)]:
        d += 1
    return d


class Audit:
    def __init__(self) -> None:
        self.ok = True
        self.rows: list[dict[str, object]] = []

    def check(self, name: str, condition: bool, detail: object) -> None:
        passed = bool(condition)
        self.ok &= passed
        self.rows.append({"name": name, "passed": passed, "detail": detail})
        print(("PASS" if passed else "FAIL"), name, json.dumps(detail, default=str))


def check_direct_partitions(audit: Audit) -> None:
    for A in FRESH_HEIGHTS:
        groups = direct_pair_partition(A)
        multiple = sorted(
            (reading, tuple(fibre))
            for reading, fibre in groups.items()
            if len(fibre) != 1
        )
        sizes = sorted({len(fibre) for fibre in groups.values()})
        audit.check(
            f"independent_direct_partition_A{A}",
            len(groups) == 2**A - 1
            and sizes == [1, 2]
            and multiple == [((0, 0), (0, 1))],
            {
                "A": A,
                "domain_size": 2**A,
                "reading_count": len(groups),
                "fibre_sizes": sizes,
                "non_singletons": multiple,
            },
        )


def check_word_bijection(audit: Audit) -> None:
    failures = []
    checked = 0
    partitions = {N: direct_pair_partition(N) for N in WORD_LENGTHS if N >= 6}
    for N in WORD_LENGTHS:
        seen: set[int] = set()
        for word in itertools.product((0, 1), repeat=N):
            checked += 1
            seed = cylinder_seed(word)
            seen.add(seed)
            if rational_word(Fraction(seed), N) != word:
                failures.append((N, word, seed, "forward"))
                break

            groups = partitions.get(N)
            if groups is not None:
                reading = (direct_residue(seed, 4, 3), direct_residue(seed, N, 1))
                fibre = groups[reading]
                expected = [0, 1] if seed in (0, 1) else [seed]
                if fibre != expected:
                    failures.append((N, word, seed, "decoder", fibre, expected))
                    break
        if len(seen) != 2**N:
            failures.append((N, "bijection_cardinality", len(seen), 2**N))
        if failures:
            break
    audit.check(
        "independent_cylinder_word_bijection_N_le_12",
        not failures,
        {"words_checked": checked, "failures": failures[:5]},
    )


def check_exceptional_fibre(audit: Audit) -> None:
    N = 80
    word0 = rational_word(Fraction(0), N)
    word1 = rational_word(Fraction(1), N)
    depths1 = tuple(period_depth((1, 0), phase) for phase in range(2))

    # Universal pd certificate on the 10-periodic word reduces to the two
    # phases.  Extra full periods only enlarge the right-hand side.
    pd_even = all(
        3 * int(depths1[j % 2]) <= 3 * int(depths1[0]) + 2 * j
        for j in range(2)
    )
    audit.check(
        "independent_exceptional_words",
        word0 == (0,) * N
        and word1 == tuple((1, 0)[k % 2] for k in range(N))
        and depths1 == (1, 0)
        and pd_even,
        {
            "seed0_prefix": "".join(map(str, word0[:16])),
            "seed1_prefix": "".join(map(str, word1[:16])),
            "seed1_depths": depths1,
            "even_phase_pd_reduction": pd_even,
        },
    )


def check_eventually_one_witness(audit: Audit) -> None:
    rows = []
    failures = []
    for A in WITNESS_HEIGHTS:
        prefix = rational_word(Fraction(1), A)
        witness = eventually_one_seed(prefix)
        got = rational_word(witness, A + 32)
        wanted = prefix + (1,) * 32
        modulus = 2**A
        residue = (
            witness.numerator
            * pow(witness.denominator, -1, modulus)
        ) % modulus
        state = witness
        for _ in range(A):
            state = rational_shortcut(state)
        row = {
            "A": A,
            "seed": str(witness),
            "seed_mod_2powA": residue,
            "state_after_prefix": str(state),
            "word_matches": got == wanted,
        }
        rows.append(row)
        if not (
            witness < 0
            and residue == 1
            and state == -1
            and got == wanted
        ):
            failures.append(row)
    audit.check(
        "independent_eventually_one_witness",
        not failures,
        {"rows": rows, "failures": failures},
    )


def check_lift_loss(audit: Audit) -> None:
    # A fresh conductor witness, smaller than the main driver's D=13 row.
    D = 5
    b = 1
    shifted = b - D
    v2_b = 0
    v2_shifted = 0
    n = abs(shifted)
    while n % 2 == 0:
        v2_shifted += 1
        n //= 2
    audit.check(
        "independent_L568_integer_lift_loss_D5",
        b % D == shifted % D and v2_b == 0 and v2_shifted == 2,
        {
            "D": D,
            "state": "-1/5",
            "unshifted_lift": b,
            "translated_lift": shifted,
            "same_residue": b % D == shifted % D,
            "valuations": [v2_b, v2_shifted],
        },
    )


def main() -> int:
    args = parse_args()
    audit = Audit()
    check_direct_partitions(audit)
    check_word_bijection(audit)
    check_exceptional_fibre(audit)
    check_eventually_one_witness(audit)
    check_lift_loss(audit)
    result = {
        "scope": (
            "Independent direct enumeration at fresh heights 6,7,9,11,14,17; "
            "all finite words through length 12; exact rational witnesses at "
            "heights 6,11,17. Universal claims remain prose proofs."
        ),
        "checks": audit.rows,
        "all_passed": audit.ok,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, default=str) + "\n")
    print(("PASS" if audit.ok else "FAIL"), "independent rendering check")
    print("WROTE", args.output)
    return 0 if audit.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
