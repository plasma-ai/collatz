#!/usr/bin/env python3
"""Independent exact checks for the L604 seed-lift law.

The author's principal generation routes are parity schedules realized by a
closed cylinder inverse and forward shortcut-T orbits.  This checker instead
constructs hits quotient-first from H' in the positive-term recurrence and
solves residues by one-bit Hensel lifting.  Its short arbitrary-prefix leg uses
an exhaustive truth table and a closed carry sum.  Thus its main reproduction
does not share the author's modular-inverse/schedule-generation bug class.
"""

from __future__ import annotations

import argparse
import itertools


Word = tuple[int, ...]


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_word(x: int, length: int) -> Word:
    out: list[int] = []
    for _ in range(length):
        out.append(x & 1)
        x = shortcut(x)
    return tuple(out)


def closed_carry(word: Word) -> int:
    """Finite carry as a closed sum, not the author's update recursion."""
    return sum(
        bit * (1 << j) * 3 ** sum(word[j + 1 :])
        for j, bit in enumerate(word)
    )


def zero_carry(word: Word) -> int:
    return sum(
        (1 - bit) * (1 << j) * 3 ** sum(word[j + 1 :])
        for j, bit in enumerate(word)
    )


def solve_odd_residue_bitwise(coefficient: int, carry: int, exponent: int) -> int:
    """Solve coefficient*r + carry = 0 mod 2^exponent one bit at a time."""
    assert coefficient & 1 and carry & 1 and exponent >= 1
    r = 1
    assert (coefficient * r + carry) % 2 == 0
    for bit in range(1, exponent):
        if (coefficient * r + carry) % (1 << (bit + 1)):
            r += 1 << bit
        assert (coefficient * r + carry) % (1 << (bit + 1)) == 0
    assert 0 < r < (1 << exponent) and r & 1
    return r


def quotient_first_hits(d: int, v: Word, d_next: int, count: int = 3) -> list[tuple[int, int]]:
    """Generate (H,H') by scanning the positive quotient H', not residues."""
    h = len(v)
    b = sum(v)
    k0 = zero_carry(v)
    p3 = 3 ** (d + b)
    modulus = 1 << (h + d_next)
    hits: list[tuple[int, int]] = []
    # H' solutions form one class modulo p3; 4*p3 is enough for three
    # positive solutions after discarding a possible nonpositive first H.
    for h_next in range(1, 4 * p3 + 1):
        numerator = modulus * h_next - k0
        if numerator > 0 and numerator % p3 == 0:
            H = numerator // p3
            if H & 1:
                hits.append((H, h_next))
                if len(hits) == count:
                    return hits
    raise AssertionError(("quotient-first search exhausted", d, v, d_next))


def check_quotient_first_general_form() -> tuple[int, dict[str, int]]:
    checks = 0
    faces = {"inactive_k0": 0, "active_k0": 0, "inactive_kpos": 0, "active_kpos": 0}
    for h in range(1, 6):
        for tail in itertools.product((0, 1), repeat=h - 1):
            v = (0,) + tail
            k0 = zero_carry(v)
            assert k0 & 1
            for d in range(1, 6):
                for d_next in range(1, 5):
                    A = h + d_next
                    modulus = 1 << A
                    r = solve_odd_residue_bitwise(3 ** (d + sum(v)), k0, A)
                    hits = quotient_first_hits(d, v, d_next)
                    assert {H % modulus for H, _ in hits} == {r}
                    for H, H_next in hits:
                        assert modulus * H_next == 3 ** (d + sum(v)) * H + k0
                        k = (H - r) // modulus
                        assert k >= 0 and H == r + k * modulus
                        x = (1 << d) * H - 1
                        expected = (1,) * d + v + (1,) * d_next
                        assert parity_word(x, len(expected)) == expected
                        if v == (0,) * h:
                            active = r >= (1 << h)
                            faces[("active_" if active else "inactive_") + ("kpos" if k else "k0")] += 1
                            assert (H < (1 << h)) == (not active and k == 0)
                            if k:
                                assert H > modulus
                        checks += 1
    assert all(value > 0 for value in faces.values()), faces
    return checks, faces


def check_adjacent_gap() -> int:
    checks = 0
    for d in range(1, 33):
        for d_next in range(3, 13):
            for g in range(1, 17):
                r0 = solve_odd_residue_bitwise(3**d, (1 << g) - 1, g + d_next)
                r1 = solve_odd_residue_bitwise(
                    3**d, (1 << (g + 1)) - 1, g + 1 + d_next
                )
                assert r0 >= (1 << g) or r1 >= (1 << (g + 1)), (d, d_next, g)
                checks += 1
    return checks


def least_realizer_truth_table(word: Word) -> int:
    modulus = 1 << len(word)
    matches = [m for m in range(modulus) if parity_word(m, len(word)) == word]
    assert len(matches) == 1
    return matches[0]


def check_arbitrary_prefix_transfer() -> int:
    checks = 0
    prefixes: list[Word] = [()]
    for t in range(1, 4):
        prefixes.extend(p for p in itertools.product((0, 1), repeat=t) if p[-1] == 0)
    for prefix in prefixes:
        for d, g, d_next in itertools.product(range(1, 4), repeat=3):
            word = prefix + (1,) * d + (0,) * g + (1,) * d_next
            M = least_realizer_truth_table(word)
            assert M >= 1
            t = len(prefix)
            x = M
            for _ in range(t):
                x = shortcut(x)
            assert (x + 1) % (1 << d) == 0
            H = (x + 1) >> d
            modulus = 1 << (g + d_next)
            r = solve_odd_residue_bitwise(3**d, (1 << g) - 1, g + d_next)
            k = (H - r) // modulus
            assert k >= 0 and H == r + k * modulus
            O_t = sum(prefix)
            C_t = closed_carry(prefix)
            assert 3**O_t * M == (1 << (t + d)) * H - C_t - (1 << t)
            assert 3**O_t * M >= (1 << (t + d)) * r - C_t - (1 << t)
            checks += 1
    return checks


def run_pairs(word: Word) -> list[tuple[int, int, int]]:
    runs: list[tuple[int, int, int]] = []
    i = 0
    while i < len(word):
        if word[i] == 0:
            i += 1
            continue
        t = i
        while i < len(word) and word[i] == 1:
            i += 1
        d = i - t
        z = i
        while i < len(word) and word[i] == 0:
            i += 1
        runs.append((t, d, i - z))
    return runs


def check_saturation_families() -> int:
    checks = 0
    for N in (32, 64, 96):
        for offset in (1, 3, 5):
            M = (1 << N) - offset
            word = parity_word(M, 160)
            runs = run_pairs(word)
            for (t, d, g), (t_next, d_next, _) in zip(runs, runs[1:]):
                if g == 0 or t_next != t + d + g:
                    continue
                x = M
                for _ in range(t):
                    x = shortcut(x)
                H = (x + 1) >> d
                modulus = 1 << (g + d_next)
                r = solve_odd_residue_bitwise(3**d, (1 << g) - 1, g + d_next)
                assert H % modulus == r
                assert (H < (1 << g)) == (r < (1 << g) and H == r)
                O_t = sum(word[:t])
                C_t = closed_carry(word[:t])
                assert 3**O_t * M == (1 << (t + d)) * H - C_t - (1 << t)
                checks += 1
    assert checks > 100
    return checks


def negative_control() -> None:
    # Named input: (d,g,d',H)=(1,1,3,5) realizes 10111.  The false
    # inverse direction gives residue 13 mod 16 rather than 5 mod 16.
    d, g, d_next, H = 1, 1, 3, 5
    modulus = 1 << (g + d_next)
    false_r = (pow(3, d, modulus) * (1 - (1 << g))) % modulus
    assert H % modulus == false_r, "EXPECTED RED: (d,g,d',H)=(1,1,3,5)"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()
    if args.negative_control:
        negative_control()
        return 0
    general, faces = check_quotient_first_general_form()
    adjacent = check_adjacent_gap()
    prefix = check_arbitrary_prefix_transfer()
    saturation = check_saturation_families()
    print(f"quotient-first generalized hits = {general}; dichotomy faces = {faces}")
    print(f"bit-lift adjacent-gap triples = {adjacent}")
    print(f"truth-table arbitrary-prefix transfers = {prefix}")
    print(
        "saturation-family orbit pairs = "
        f"{saturation} (2^N-1, 2^N-3, 2^N-5; N=32,64,96)"
    )
    print("L604CARD INDEPENDENT EXACT CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
