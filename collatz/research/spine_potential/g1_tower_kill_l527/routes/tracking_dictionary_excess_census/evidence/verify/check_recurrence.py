#!/usr/bin/env python3
"""Independent exact checks for the RECURRENCE docket row.

The author's machine route follows positive integer orbits and discovers pd
pairs.  This route generates finite parity cylinders backwards from their
words, evaluates the displayed identities as rational/integer identities, and
only then realizes selected cylinders by their least positive representatives.
The generation direction and the decision primitive are therefore disjoint
from the author's orbit-first enumeration.
"""

from __future__ import annotations

import argparse
import itertools
from fractions import Fraction


Word = tuple[int, ...]


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    if x <= 0:
        raise ValueError("v2 expects a positive integer")
    return (x & -x).bit_length() - 1


def carry(word: Word) -> int:
    """Closed sum, not the author's forward carry recursion."""
    return sum(
        bit * (1 << j) * 3 ** sum(word[j + 1 :])
        for j, bit in enumerate(word)
    )


def zero_carry(word: Word) -> int:
    return sum(
        (1 - bit) * (1 << j) * 3 ** sum(word[j + 1 :])
        for j, bit in enumerate(word)
    )


def cylinder_residue(word: Word) -> int:
    if not word:
        return 0
    modulus = 1 << len(word)
    return (-carry(word) * pow(3, -sum(word), modulus)) % modulus


def frac_mod_2pow(q: Fraction, n: int) -> int:
    modulus = 1 << n
    return (q.numerator * pow(q.denominator, -1, modulus)) % modulus


def parities(x: int, length: int) -> Word:
    out = []
    for _ in range(length):
        out.append(x & 1)
        x = T(x)
    return tuple(out)


def check_lemma_z(max_len: int = 10) -> int:
    checked = 0
    # Reverse lexicographic product generation differs from the author's
    # little-endian integer-mask enumeration.
    for n in range(max_len + 1):
        for word in itertools.product((1, 0), repeat=n):
            delta = 3 ** sum(word) - carry(word) - (1 << n)
            k0 = zero_carry(word)
            assert delta == -k0, (word, delta, k0)
            assert 3 ** sum(word) == carry(word) + (1 << n) - k0
            assert delta <= 0
            assert (delta == 0) == all(word)
            checked += 1
    return checked


def check_window_and_transfer() -> tuple[int, int, int]:
    window_checks = boundary_checks = nested_checks = 0
    for t in range(5):
        for prefix in itertools.product((1, 0), repeat=t):
            Ot, Ct = sum(prefix), carry(prefix)
            A = Fraction(-(Ct + (1 << t)), 3**Ot)
            for L in range(1, 5):
                through = prefix + (1,) * L
                Oend, Cend = sum(through), carry(through)
                rho = Fraction(-Cend, 3**Oend)
                assert rho == A + Fraction(1 << (t + L), 3**Oend)
                assert frac_mod_2pow(A, t + L) == cylinder_residue(through)
                # Converse cylinder check: independently selected positive
                # representatives of the residue have precisely the word.
                r = cylinder_residue(through)
                modulus = 1 << len(through)
                for q in (1, 3):
                    assert parities(r + q * modulus, len(through)) == through
                window_checks += 1

                for s in range(1, L + 1):
                    nested_prefix = prefix + (1,) * s
                    On, Cn = sum(nested_prefix), carry(nested_prefix)
                    An = Fraction(-(Cn + (1 << (t + s))), 3**On)
                    assert An == A
                    nested_checks += 1

                for h in range(1, 5):
                    for tail in itertools.product((1, 0), repeat=h - 1):
                        gap = (0,) + tail
                        at_prime = prefix + (1,) * L + gap
                        Op, Cp = sum(at_prime), carry(at_prime)
                        Ap = Fraction(-(Cp + (1 << len(at_prime))), 3**Op)
                        expected = A - Fraction(
                            (1 << (t + L)) * zero_carry(gap), 3**Op
                        )
                        assert Ap == expected, (prefix, L, gap, Ap, expected)
                        boundary_checks += 1
    return window_checks, boundary_checks, nested_checks


def check_hit_recurrence() -> tuple[int, int]:
    boundary = nested = 0
    for L in range(1, 5):
        for h in range(1, 5):
            for tail in itertools.product((1, 0), repeat=h - 1):
                gap = (0,) + tail
                b = sum(gap)
                for Lp in range(1, 5):
                    # Appending a zero pins the second depth exactly.  Generate
                    # the state backwards from the complete parity cylinder.
                    word = (1,) * L + gap + (1,) * Lp + (0,)
                    y = cylinder_residue(word)
                    assert y >= 1 and parities(y, len(word)) == word
                    yp = y
                    for _ in range(L + h):
                        yp = T(yp)
                    H = (y + 1) >> L
                    Hp = (yp + 1) >> Lp
                    assert H & 1 and Hp & 1
                    assert (1 << (h + Lp)) * Hp == (
                        3 ** (L + b) * H + zero_carry(gap)
                    )
                    assert Lp == v2(3 ** (L + b) * H + zero_carry(gap)) - h
                    boundary += 1

        # A separate backwards-generated all-odd cylinder checks the nested
        # quotient identity at every interior time.
        word = (1,) * (L + 1) + (0,)
        y = cylinder_residue(word)
        for s in range(1, L + 1):
            ys = y
            for _ in range(s):
                ys = T(ys)
            H = (y + 1) >> (L + 1)
            Hs = (ys + 1) >> (L + 1 - s)
            assert Hs == 3**s * H
            nested += 1
    return boundary, nested


def check_integer_wall() -> int:
    checks = 0
    seeds = [1, 3, 6375]
    for N in (32, 64, 96):
        seeds.extend(((1 << N) - 1, (1 << N) - 3, (1 << N) - 5))
    for m in seeds:
        B = m.bit_length()
        word = parities(m, B + 5)
        previous = None
        for n in range(B, B + 5):
            r = cylinder_residue(word[:n])
            assert r == m, (m, n, r)
            if previous is not None:
                assert (r - previous) // (1 << (n - 1)) == 0
            previous = r
            checks += 1
    return checks


def is_pd_for_convergent_state(x: int, cap: int = 10_000) -> bool:
    """Exact after reaching 1: later 1,2-cycle score maxima strictly fall."""
    initial = 3 * v2(x + 1)
    best = initial
    y = x
    for k in range(1, cap + 1):
        y = T(y)
        best = max(best, 3 * v2(y + 1) - 2 * k)
        if y == 1:
            # The next return to 1 is two steps later, lowering the score by 4.
            return best == initial
    raise RuntimeError(f"termination cap exhausted for {x}")


def scope_probe() -> None:
    assert v2(8 + 1) == 0 and is_pd_for_convergent_state(8)
    assert v2(4 + 1) == 0 and is_pd_for_convergent_state(4)
    print("SCOPE COUNTEREXAMPLE: seed 3 reaches depth-zero pd states x=8 and x=4")
    print("author times=[... if flag[j] and depth[j] >= 1] omits both")


def check_anchor_horn_obstruction(terms: int = 64) -> None:
    """Finite audit of the infinite family proved algebraically in the report."""
    depths = [i + 2 for i in range(terms + 1)]
    gaps = [(3 * depths[i + 1] + 1) // 2 for i in range(terms)]
    t = 0
    scores = []
    for i in range(terms):
        scores.append(3 * depths[i] - 2 * t)
        assert 3 * depths[i + 1] - 2 * gaps[i] <= 0
        t += depths[i] + gaps[i]
    assert all(a > b for a, b in zip(scores, scores[1:]))
    print(
        "ANCHOR-HORN OBSTRUCTION: d_i=i+2 grows, while "
        "g_i=ceil(3*d_(i+1)/2) gives Q_i=0 and a pd depth-one point per block"
    )


def negative_control() -> None:
    # Named failing input: word (0).  The false sign delta=+K0 must fail.
    word = (0,)
    delta = 3 ** sum(word) - carry(word) - (1 << len(word))
    assert delta == zero_carry(word), "EXPECTED RED: word (0) refutes delta=+K0"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    parser.add_argument("--scope-probe", action="store_true")
    parser.add_argument("--constant-only", action="store_true")  # CLI symmetry
    args = parser.parse_args()
    if args.negative_control:
        negative_control()
        return 0
    if args.scope_probe:
        scope_probe()
        return 0
    if args.constant_only:
        raise SystemExit("--constant-only belongs to the PDHORIZON harness")

    z = check_lemma_z()
    w, b, n = check_window_and_transfer()
    hb, hn = check_hit_recurrence()
    wall = check_integer_wall()
    scope_probe()
    check_anchor_horn_obstruction()
    print(f"LEMMA Z words checked = {z}")
    print(f"window/boundary-transfer/nested-transfer = {w}/{b}/{n}")
    print(f"boundary-hit/nested-hit = {hb}/{hn}")
    print(f"integer-wall checks = {wall} (includes 2^N-1,-3,-5 at N=32,64,96)")
    print("RECURRENCE INDEPENDENT EXACT CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
