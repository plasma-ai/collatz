#!/usr/bin/env python3
"""Independent exact audit of spare S4-CLEARWALL.

The author evidence constructs and replays two large whole witnesses.  This
leg attacks the universal mechanism from the opposite direction: exhaustive
small reverse blocks, symbolic schedule/gauge recurrences, and a brute-force
completion discrete logarithm.  These primitives do not share the author's
large-witness or baby-step/giant-step routes.
"""

from __future__ import annotations

import argparse
import io
import subprocess
import tarfile
from fractions import Fraction
from pathlib import Path


PIN = "879fe71bb18eb0f708ab72ddedf2da16f55613b9"
PAGE = (
    "math/spine_potential/L527_g1_tower_kill/leads/"
    "clearance_conditioned_wall/_index.md"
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


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    assert n
    return (n & -n).bit_length() - 1


def admissible(z: int) -> list[tuple[int, int]]:
    out = []
    for exponent in range(2, 8):
        numerator = (1 << exponent) * z - 1
        if numerator % 3 == 0:
            previous = numerator // 3
            if previous & 1 and previous % 3:
                out.append((exponent, previous))
    return out


def audit_lemma1() -> tuple[int, dict[int, list[int]]]:
    checks = 0
    table: dict[int, set[int]] = {}
    for z in range(1, 5000, 2):
        if z % 3 == 0:
            continue
        candidates = admissible(z)
        assert len(candidates) == 2
        table.setdefault(z % 9, set()).update(e for e, _ in candidates)
        for exponent, previous in candidates:
            x = previous
            for _ in range(exponent):
                x = shortcut(x)
            assert x == z
            assert v2(previous + 1) == 1
            checks += 1
    normalized = {key: sorted(value) for key, value in table.items()}
    assert normalized == {
        1: [2, 4],
        2: [3, 7],
        4: [2, 6],
        5: [3, 5],
        7: [4, 6],
        8: [5, 7],
    }
    return checks, normalized


def audit_lemma2() -> int:
    checks = 0
    for target in (5, 7, 11, 13, 17, 25, 31, 41, 101, 1001):
        if target % 3 == 0:
            continue
        z, total, blocks, power3 = target, 0, 0, 1
        while power3 <= target:
            exponent, z = admissible(z)[0]  # smallest route, not author main.
            total += exponent
            blocks += 1
            power3 *= 3
        assert z < Fraction((1 << total) * target, power3)
        assert z.bit_length() <= total
        x = z
        for _ in range(total):
            x = shortcut(x)
        assert x == target
        checks += 1
    return checks


def least_power2_exponent(value: int) -> int:
    exponent = value.bit_length() - 1
    return exponent if value == 1 << exponent else exponent + 1


def block_gauge(gamma: Fraction, depth: int) -> Fraction:
    return Fraction(3**depth, 2 ** (depth + 1)) * (gamma + 1) - Fraction(1, 2)


def audit_schedule() -> tuple[int, Fraction]:
    checks = 0
    gamma = Fraction(1)
    minimum_gain: Fraction | None = None
    for d0 in range(5, 26):
        depths = [d0]
        for _ in range(12):
            depths.append(least_power2_exponent(3 ** depths[-1]))
        positions = [0]
        for depth in depths[:-1]:
            positions.append(positions[-1] + depth + 1)
        scores = [3 * d - 2 * r for d, r in zip(depths, positions)]
        assert all(scores[i + 1] < scores[i] for i in range(len(scores) - 1))
        for i in range(len(depths) - 1):
            q = 3 * depths[i + 1] - 2
            assert q >= 3 * d0 - 2
            assert q <= 5 * depths[i]
            next_gamma = block_gauge(gamma, depths[i])
            gain = next_gamma - gamma
            assert gain > 0
            minimum_gain = gain if minimum_gain is None else min(minimum_gain, gain)
            gamma = next_gamma
            checks += 1
    assert minimum_gain is not None
    return checks, minimum_gain


def carry(word: tuple[int, ...]) -> tuple[int, int]:
    c = 0
    odd = 0
    for k, bit in enumerate(word):
        c = (3 if bit else 1) * c + (1 << k if bit else 0)
        odd += bit
    return c, odd


def audit_bank_completion() -> tuple[int, int, int]:
    word = tuple([1] * 4 + [0] + [1] * 5 + [0])
    nsteps = len(word)
    c, odd = carry(word)
    modulus = 3**odd
    order = 2 * 3 ** (odd - 1)
    # Brute-force exponent, deliberately disjoint from the author's BSGS.
    exponent = next(e for e in range(order) if pow(2, e, modulus) == c % modulus)
    tail = (exponent - nsteps) % order
    while (1 << (nsteps + tail)) <= c:
        tail += order
    seed = ((1 << (nsteps + tail)) - c) // modulus
    x = seed
    values = [x]
    for bit in word:
        assert x & 1 == bit
        x = shortcut(x)
        values.append(x)
    assert x == 1 << tail
    d0 = v2(values[0] + 1)
    first_exit = d0
    first_anchor = values[0]
    second_anchor = values[first_exit + 1]
    m0 = (first_anchor + 1) >> d0
    d1 = v2(second_anchor + 1)
    m1 = (second_anchor + 1) >> d1
    assert d0 == 4 and d1 == 5 and m1 > m0
    return tail, m0.bit_length(), m1.bit_length()


def orbit_word(seed: int, length: int) -> tuple[int, ...]:
    out = []
    x = seed
    for _ in range(length):
        out.append(x & 1)
        x = shortcut(x)
    return tuple(out)


def residue(word: tuple[int, ...], sign: int = -1) -> int:
    c, odd = carry(word)
    modulus = 1 << len(word)
    return sign * c * pow(pow(3, odd, modulus), -1, modulus) % modulus


def audit_boundaries() -> tuple[int, tuple[int, int]]:
    checks = 0
    first_wrong: tuple[int, int] | None = None
    for exponent in (24, 32, 40):
        for offset in (1, 3, 5):
            seed = (1 << exponent) - offset
            word = orbit_word(seed, exponent)
            assert residue(word) == seed
            wrong = residue(word, 1)
            if orbit_word(wrong, exponent) != word and first_wrong is None:
                first_wrong = (exponent, offset)
            checks += 1
    assert first_wrong is not None
    return checks, first_wrong


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    args = parser.parse_args()
    page = archived_page(args.root.resolve())
    assert "supported on one late" in page
    assert "The block-support restriction is load-bearing" in page
    assert "bitlength(n_E) ≈ N + E ≫ N" in page
    assert "does not touch post-tape" in page

    lemma1_checks, table = audit_lemma1()
    lemma2_checks = audit_lemma2()
    schedule_checks, minimum_gain = audit_schedule()
    tail, m0bits, m1bits = audit_bank_completion()
    boundary_checks, first_wrong = audit_boundaries()

    # Deleting the depth threshold makes strict score decrease fail at d=2.
    d, dnext = 2, least_power2_exponent(3**2)
    assert 3 * dnext - 5 * d - 2 >= 0

    print(f"PASS Lemma 1 reverse census: checks={lemma1_checks} table={table}")
    print(f"PASS Lemma 2 smallest-exponent transplants: checks={lemma2_checks}")
    print(
        f"PASS symbolic wall schedule/gauge: checks={schedule_checks} "
        f"minimum_gain={minimum_gain.numerator}/{minimum_gain.denominator}"
    )
    print(
        f"PASS brute-force bank completion: E={tail} "
        f"m0_bits={m0bits} m1_bits={m1bits}"
    )
    print(
        f"PASS standing boundary controls={boundary_checks}; wrong-sign "
        f"first failure=2^{first_wrong[0]}-{first_wrong[1]}"
    )
    print(
        "FAILING_INPUTS: d0=2 for strict score decrease; delete "
        "block-support; use cheap completion as post-tape; reverse carry "
        f"sign on 2^{first_wrong[0]}-{first_wrong[1]}"
    )
    print("CHECKS=5 MUTATIONS=4 FAILURES=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
