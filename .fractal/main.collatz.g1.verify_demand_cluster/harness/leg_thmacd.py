#!/usr/bin/env python3
"""Structurally disjoint audit of the THMACD dictionary package.

Author route: enumerate odd residues, run their shortcut orbits, and group the
resulting words; the staircase author leg then bit-lifts words one bit at a
time.

Verifier route: enumerate words and compute their cylinder residues directly
from the closed carry congruence

    R_N = -C_N * 3^{-O_N} (mod 2^N).

The conditional law is then checked by arithmetic-progressions and exhaustive
unions of cylinders, while staircase residues come from the rational fixed
point by modular inversion.  These primitives do not share the author's
forward-orbit enumeration or triangular-lift bug classes.  Exact integers and
``fractions.Fraction`` are used for every verdict-bearing comparison.
"""

from __future__ import annotations

import argparse
import io
import subprocess
import tarfile
from collections import defaultdict
from fractions import Fraction
from math import gcd
from pathlib import Path


PIN = "879fe71bb18eb0f708ab72ddedf2da16f55613b9"
PAGE = (
    "math/spine_potential/L527_g1_tower_kill/routes/"
    "deficit_correlation_closure/_index.md"
)


def archived_page(root: Path) -> str:
    proc = subprocess.run(
        ["git", "archive", "--format=tar", PIN, PAGE],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
    )
    with tarfile.open(fileobj=io.BytesIO(proc.stdout), mode="r:") as archive:
        member = archive.extractfile(PAGE)
        assert member is not None
        return member.read().decode()


def carry_data(word: tuple[int, ...]) -> tuple[int, int]:
    c = 0
    ones = 0
    for k, bit in enumerate(word):
        c = (3 if bit else 1) * c + (1 << k if bit else 0)
        ones += bit
    return c, ones


def residue_from_word(word: tuple[int, ...], wrong_sign: bool = False) -> int:
    n = len(word)
    if n == 0:
        return 0
    modulus = 1 << n
    c, ones = carry_data(word)
    inv = pow(pow(3, ones, modulus), -1, modulus)
    sign = 1 if wrong_sign else -1
    return (sign * c * inv) % modulus


def word_of_seed(seed: int, n: int) -> tuple[int, ...]:
    out: list[int] = []
    x = seed
    for _ in range(n):
        bit = x & 1
        out.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    return tuple(out)


def odd_words(n: int):
    for tail in range(1 << (n - 1)):
        yield (1,) + tuple((tail >> j) & 1 for j in range(n - 1))


def dictionary_at(n: int) -> dict[tuple[int, ...], int]:
    result = {word: residue_from_word(word) for word in odd_words(n)}
    assert len(set(result.values())) == 1 << (n - 1)
    return result


def audit_conditional_law() -> tuple[int, int]:
    total_words = 0
    cylinder_checks = 0
    for n in range(4, 16):
        dictionary = dictionary_at(n)
        total_words += len(dictionary)
        for word, residue in dictionary.items():
            assert word_of_seed(residue, n) == word
        for r in range(1, n + 1):
            groups: dict[tuple[int, ...], list[int]] = defaultdict(list)
            for word, residue in dictionary.items():
                groups[word[:r]].append(residue)
            assert len(groups) == 1 << (r - 1)
            for prefix, residues in groups.items():
                base = residue_from_word(prefix)
                assert sorted(residues) == list(range(base, 1 << n, 1 << r))
                for k in range(0, n - r + 1):
                    count = sum(
                        n - residue.bit_length() >= k for residue in residues
                    )
                    assert count * (1 << k) == len(residues)
                for k in range(n - r + 1, n + 1):
                    selected = [
                        residue
                        for residue in residues
                        if n - residue.bit_length() >= k
                    ]
                    assert selected in ([], [base])
                cylinder_checks += 1
    assert total_words == 32_760

    # Exhaust every nonempty union of r-prefix cylinders at a small level.
    n, r = 8, 4
    dictionary = dictionary_at(n)
    groups: dict[tuple[int, ...], list[int]] = defaultdict(list)
    for word, residue in dictionary.items():
        groups[word[:r]].append(residue)
    prefixes = list(groups)
    union_checks = 0
    for mask in range(1, 1 << len(prefixes)):
        event = [
            residue
            for i, prefix in enumerate(prefixes)
            if (mask >> i) & 1
            for residue in groups[prefix]
        ]
        for k in range(0, n - r + 1):
            selected = sum(n - residue.bit_length() >= k for residue in event)
            assert selected * (1 << k) == len(event)
            union_checks += 1
    return cylinder_checks, union_checks


def audit_empty_event_quantifier(page: str) -> bool:
    foundations = page.split("## Foundations", 1)[1].split(
        "## The supply frontier", 1
    )[0]
    filed_any = "Conditioned on ANY event" in foundations
    fenced = (
        "positive-probability event" in foundations
        or "nonempty event" in foundations
        or "event of positive" in foundations
    )
    undefined = False
    try:
        Fraction(0, 0)
    except ZeroDivisionError:
        undefined = True
    return filed_any and not fenced and undefined


def audit_rigidity() -> int:
    checks = 0
    for n in range(4, 13):
        dictionary = dictionary_at(n)
        for b in range(1, n + 1):
            from_dictionary = {
                word for word, residue in dictionary.items() if residue < (1 << b)
            }
            from_short_integers = {
                word_of_seed(seed, n) for seed in range(1, 1 << b, 2)
            }
            assert from_dictionary == from_short_integers
            checks += 1
    return checks


def staircase_residue(depth: int, blocks: int) -> tuple[int, int, int]:
    period = depth + 1
    n = period * blocks
    c = 3**depth - 2**depth
    denominator = 2 ** (depth + 1) - 3**depth
    modulus = 1 << n
    residue = c * pow(denominator % modulus, -1, modulus) % modulus
    return residue, c, denominator


def audit_staircases() -> tuple[int, int]:
    identity_checks = 0
    capacity_checks = 0
    for depth in range(2, 13):
        period = depth + 1
        for blocks in (1, 2, 3, 7, 20):
            word = tuple(([1] * depth + [0]) * blocks)
            rational_residue, _, _ = staircase_residue(depth, blocks)
            assert rational_residue == residue_from_word(word)
            assert word_of_seed(rational_residue, period * blocks) == word
            identity_checks += 1
        for blocks in range(1, 257):
            residue, c, denominator = staircase_residue(depth, blocks)
            n = period * blocks
            deficit = n - residue.bit_length()
            bred = abs(denominator) // gcd(abs(denominator), c)
            # Exact form of deficit <= log2(B_red)+2.
            assert deficit <= 2 or (1 << (deficit - 2)) <= bred
            # The claimed k=2 demand is 2p, and B_red < 3^D < 2^(2D).
            assert bred < 3**depth < 1 << (2 * depth)
            assert deficit < 2 * period
            capacity_checks += 1

    # Repaired corner: D=1 is the positive 1<->2 cycle.  Its residues are
    # identically 1 and its deficits 2m-1, so the bounded-capacity conclusion
    # is false if the D>=2 fence is deleted.
    d1_deficits = []
    for blocks in range(1, 6):
        residue, _, denominator = staircase_residue(1, blocks)
        assert denominator == 1 and residue == 1
        assert word_of_seed(1, 2 * blocks) == tuple([1, 0] * blocks)
        d1_deficits.append(2 * blocks - residue.bit_length())
    assert d1_deficits == [1, 3, 5, 7, 9]
    return identity_checks, capacity_checks


def audit_boundary_skeletons() -> tuple[int, tuple[int, int]]:
    controls = 0
    first_wrong_sign_failure: tuple[int, int] | None = None
    for exponent in (24, 32, 40):
        for offset in (1, 3, 5):
            seed = (1 << exponent) - offset
            word = word_of_seed(seed, exponent)
            residue = residue_from_word(word)
            assert residue == seed
            assert exponent - residue.bit_length() == 0
            wrong = residue_from_word(word, wrong_sign=True)
            if word_of_seed(wrong, exponent) != word:
                if first_wrong_sign_failure is None:
                    first_wrong_sign_failure = (exponent, offset)
            controls += 1
    assert first_wrong_sign_failure is not None
    return controls, first_wrong_sign_failure


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def first_two_pd_clear(seed: int, threshold: int) -> bool:
    depths: list[int] = []
    x = seed
    first_one: int | None = None
    clock = 0
    while True:
        depths.append(v2(x + 1))
        if x == 1 and first_one is None:
            first_one = clock
        if first_one is not None and clock >= first_one + 8:
            break
        x = (3 * x + 1) // 2 if x & 1 else x // 2
        clock += 1
    scores = [3 * depth - 2 * k for k, depth in enumerate(depths)]
    suffix = [0] * len(scores)
    running = -(10**18)
    for k in range(len(scores) - 1, -1, -1):
        running = max(running, scores[k])
        suffix[k] = running
    pd_q: list[int] = []
    for r, depth in enumerate(depths):
        if depth < 1 or (r > 0 and depths[r - 1] != 0):
            continue
        exit_clock = r + depth
        if exit_clock >= len(depths):
            continue
        if scores[r] == suffix[r]:
            pd_q.append(max(0, suffix[exit_clock] + 2 * exit_clock))
    return len(pd_q) >= 2 and pd_q[0] > threshold and pd_q[1] > threshold


def audit_atom_scope() -> tuple[Fraction, int]:
    # Independent exact reconstruction of the author table's fixed-two-link
    # G2@V=5 row.  The page's unqualified <=5% summary is false on this row.
    counts: dict[int, int] = defaultdict(int)
    hits: dict[int, int] = defaultdict(int)
    for seed in range(3, 1 << 21, 2):
        beta = seed.bit_length()
        counts[beta] += 1
        if first_two_pd_clear(seed, 5):
            hits[beta] += 1
    rates = [Fraction(hits[beta], counts[beta]) for beta in range(12, 22)]
    mean = sum(rates, Fraction()) / len(rates)
    deviations = [abs(rate - mean) / mean for rate in rates]
    maximum = max(deviations)
    assert maximum > Fraction(1, 20)
    return maximum, deviations.index(maximum) + 12


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    page = archived_page(args.root.resolve())

    cylinder_checks, union_checks = audit_conditional_law()
    empty_defect = audit_empty_event_quantifier(page)
    assert empty_defect
    rigidity_checks = audit_rigidity()
    identity_checks, capacity_checks = audit_staircases()
    controls, wrong_sign_failure = audit_boundary_skeletons()
    atom_deviation, atom_beta = audit_atom_scope()

    print(
        "PASS algebraic carry enumeration: levels 4..15 contain exactly "
        "32760 odd words; every cylinder is an AP"
    )
    print(
        f"PASS positive-event conditional law: cylinder_checks={cylinder_checks} "
        f"exhaustive_union_checks={union_checks}"
    )
    print(
        "FILED_COUNTEREXAMPLE empty first-r event: probability-zero "
        "conditioning makes P(Delta>=K | event) undefined; the page says ANY "
        "event and carries no positive-probability fence"
    )
    print(f"PASS rigidity collapse by set equality: checks={rigidity_checks}")
    print(
        f"PASS staircase rational identity/capacity for D>=2: "
        f"identities={identity_checks} capacities={capacity_checks}"
    )
    print(
        "PASS repaired D=1 corner is necessary: word (10)^m is the positive "
        "1<->2 cycle and Delta=2m-1"
    )
    print(
        f"PASS standing boundary controls: {controls} cases at exponents "
        "24,32,40 for offsets 1,3,5"
    )
    print(
        "PASS wrong-sign mutation is rejected by realization; first failing "
        f"skeleton=2^{wrong_sign_failure[0]}-{wrong_sign_failure[1]}"
    )
    print(
        "FILED_COUNTEREXAMPLE atom summary: exact G2@V=5 maximum relative "
        f"deviation={atom_deviation.numerator}/{atom_deviation.denominator} "
        f"at beta={atom_beta}, which is >1/20"
    )
    print(
        "FAILING_INPUTS: empty conditioning event; wrong dictionary sign on "
        f"2^{wrong_sign_failure[0]}-{wrong_sign_failure[1]}; delete D>=2 at "
        "D=1,m=2; replace 2^-K by 2^(-K-1); assert <=5% for G2@V=5"
    )
    print("CHECKS=8 EXPECTED_FILED_DEFECTS=2 FAILURES=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
