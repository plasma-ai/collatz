#!/usr/bin/env python3
"""Exact independent checks for the MPLUSN plausible N-family referent.

The main disjoint leg generates N2 toll states quotient-first from the unique
residue, rather than discovering run triples by advancing a seed orbit.  Small
N1 cylinders and the required saturation-family orbit checks are additional
cross-checks.  No floating-point value enters a decision.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_word(seed: int, length: int) -> list[int]:
    out: list[int] = []
    x = seed
    for _ in range(length):
        out.append(x & 1)
        x = shortcut(x)
    return out


def carry_state(word: list[int]) -> tuple[list[int], list[int], list[int]]:
    """Return O_n, C_n, and least prefix representative R_n."""
    os = [0]
    cs = [0]
    rs = [0]
    for n, bit in enumerate(word):
        os.append(os[-1] + bit)
        cs.append(3 * cs[-1] + (1 << n) if bit else cs[-1])
        mod = 1 << (n + 1)
        rs.append((-cs[-1] * pow(3, -os[-1], mod)) % mod)
    return os, cs, rs


def runs(word: list[int]) -> list[tuple[int, int, int]]:
    """Return (bit,start,length) maximal runs."""
    out: list[tuple[int, int, int]] = []
    i = 0
    while i < len(word):
        j = i + 1
        while j < len(word) and word[j] == word[i]:
            j += 1
        out.append((word[i], i, j - i))
        i = j
    return out


@dataclass(frozen=True)
class Counts:
    n1_windows: int
    n1_forcing: int
    n1_vacuous: int
    n1_gap_pairs: int
    quotient_states: int
    boundary_triples: int
    tower_block: int
    tower_t_over_l: Fraction
    tower_o_over_l: Fraction
    fixed_point_k: int
    fixed_point_value: int
    exact_log_value: int


def window_geometry(length: int, kappa: int) -> tuple[int, int, int, int]:
    """Return (span, ones, zeros, terminal u) without constructing the word."""
    u = 3 * length
    depths: list[int] = []
    while u > kappa:
        depth = (u - 3) // 5
        if depth < 1:
            raise AssertionError("tower window depth stopped being positive")
        depths.append(depth)
        u = u - 2 * depth - 2
    span = 1 + sum(depths) + len(depths)
    # The exact identity behind t_i/L_i -> 4.
    if 2 * (span - 1) != 3 * length - u:
        raise AssertionError("tower span identity failed")
    return span, sum(depths), 1 + len(depths), u


def check_claimed_tower_limit() -> tuple[int, Fraction, Fraction]:
    """Check the exact geometry exposing N1(5)'s false 4/3 limit.

    Analytically, span_i = 3 L_i/2 + 1 - u_i/2, u_i=O(i), and
    the zero inventory through block i is O(i^2).  Hence both t_i/L_i
    and O_{t_i}/L_i tend to 4, so delta_hat/L tends to
    4*log2(3)-5.  The integer certificate below separates that number
    from 4/3.
    """
    position = ones = sum_u = zero_inventory = 0
    final = None
    for i in range(1, 65):
        length = 1 << (i + 4)
        span, window_ones, window_zeros, u = window_geometry(length, 25 * (i + 1))
        sum_u += u
        t = position + span
        o_t = ones + window_ones
        zero_inventory += window_zeros
        if t - o_t != zero_inventory:
            raise AssertionError("tower zero inventory failed")
        # Sum_{j<i} L_j = L_i-32 gives this exact closed form.
        if 2 * t != 8 * length - 160 + 2 * i - sum_u:
            raise AssertionError("tower start-position closed form failed")
        final = (i, Fraction(t, length), Fraction(o_t, length))
        position = t + length
        ones = o_t + length
    assert final is not None
    i, t_ratio, o_ratio = final
    if abs(t_ratio - 4) >= Fraction(1, 1 << 20):
        raise AssertionError("t_i/L_i did not approach 4 at the checked scale")
    if abs(o_ratio - 4) >= Fraction(1, 1 << 20):
        raise AssertionError("O_t/L_i did not approach 4 at the checked scale")
    # Equality with 4/3 would require log2(3)=19/12.  In fact it is larger.
    if not 3**12 > 2**19:
        raise AssertionError("exact limit-separation certificate failed")
    return i, t_ratio, o_ratio


def check_author_fixed_point_counterexample() -> tuple[int, int, int]:
    """Exact counterexample to deficit_trend.py's claimed floor routine."""
    author_l2_3 = 29_234_206_027_478_508_735
    k = 53
    fixed = (k * author_l2_3) >> 64
    exact = (3**k).bit_length() - 1
    if not (fixed == 83 and exact == 84 and (1 << 84) < 3**53 < (1 << 85)):
        raise AssertionError("fixed-point counterexample did not reproduce")
    return k, fixed, exact


def check_n1(negative: str | None) -> tuple[int, int, int, int]:
    windows = forcing = vacuous = gaps = 0
    for t in range(0, 9):
        for mask in range(1 << t):
            prefix = [(mask >> j) & 1 for j in range(t)]
            for length in range(1, 9):
                word = prefix + [1] * length
                os, cs, rs = carry_state(word)
                o = os[t]
                c = cs[t]
                r = rs[t + length]
                numerator = (1 << (t + length)) - (1 << t) - c

                # N1(1), cross-multiplied so no rounding convention enters.
                rhs_bump = int(
                    negative == "n1" and t == 1 and mask == 0 and length == 2
                )
                if r * (3**o) < numerator + rhs_bump:
                    raise AssertionError(
                        "N1 lower-bound failure at the named cylinder "
                        f"(t,word,L)=({t},{prefix},{length})"
                    )
                windows += 1

                lam = 3**o + c
                delta = lam.bit_length() - 1 - t - length
                beta = r.bit_length() - 1
                if length >= 2 and delta <= -2:
                    if beta < -delta - 3:
                        raise AssertionError("N1 forcing constant failed")
                    forcing += 1

                delta_hat = (3**o).bit_length() - 1 - t - length
                if delta_hat >= 1:
                    # The displayed N1(1) lower bound is actually < 1/2 here,
                    # stronger than merely "below 2".
                    if not numerator * 2 < 3**o:
                        raise AssertionError("N1 vacuity implication failed")
                    vacuous += 1

                # The stated sharp family for N1(1), not an asymptotic sample.
                if mask == 0 and r != (1 << t) * ((1 << length) - 1):
                    raise AssertionError("0^t 1^L equality family failed")

                # N1(4), with a maximal run flanked by zeroes.  O_t is the
                # number of ones strictly before the left zero as well.
                flanked = prefix + [0] + [1] * length + [0]
                of, _cf, _rf = carry_state(flanked)
                start = t + 1
                delta_hat_f = (3 ** of[start]).bit_length() - 1 - start - length
                gap = start + length - (3 ** of[start]).bit_length() + 1
                if gap != -delta_hat_f:
                    raise AssertionError("N1 maximal-window gap identity failed")
                gaps += 1
    return windows, forcing, vacuous, gaps


def check_quotient_first(negative: str | None) -> int:
    """Generate local N2 states from the toll residue, not from an orbit."""
    checked = 0
    for d in range(1, 9):
        for g in range(1, 9):
            for d_next in range(1, 9):
                q = g + d_next
                modulus = 1 << q
                r = (pow(3, -d, modulus) * (1 - (1 << g))) % modulus
                if not (0 < r < modulus and r & 1):
                    raise AssertionError("toll residue must be a positive odd residue")
                for k in range(16):
                    a = r + k * modulus
                    carry = (1 << g) - 1
                    if negative == "identity" and (d, g, d_next, k) == (1, 1, 1, 0):
                        carry += 1
                    numerator = 3**d * a + carry
                    if numerator % modulus:
                        raise AssertionError(
                            "N2/positive-hit identity failed at named input "
                            f"(d,g,d_next,k)=({d},{g},{d_next},{k})"
                        )
                    a_next = numerator // modulus
                    # Exact next-run length means the quotient is odd.  Even
                    # quotients encode a longer next run and are outside N2's
                    # stated maximal-run hypothesis.
                    if not (a_next & 1):
                        continue
                    congruence = (pow(3, -d, modulus) * (1 - (1 << g))) % modulus
                    if a % modulus != congruence:
                        raise AssertionError("N2 toll congruence failed")
                    if (a < r) or ((a - r) % modulus):
                        raise AssertionError("rent-floor lift decomposition failed")
                    # This is simultaneously N2's affine recursion and the
                    # positive-term hit law with K0(0^g)=2^g-1.
                    if (1 << q) * a_next != 3**d * a + ((1 << g) - 1):
                        raise AssertionError("the two displayed identities differ")
                    checked += 1
    return checked


def visible_n2_triples(seed: int, length: int) -> list[tuple[int, int, int, int, int]]:
    word = orbit_word(seed, length)
    states = [seed]
    for _ in range(length):
        states.append(shortcut(states[-1]))
    out: list[tuple[int, int, int, int, int]] = []
    rr = runs(word)
    for i in range(len(rr) - 2):
        bit, p, d = rr[i]
        bit0, _p0, g = rr[i + 1]
        bit1, p1, d_next = rr[i + 2]
        if (bit, bit0, bit1) != (1, 0, 1):
            continue
        a = (states[p] + 1) >> d
        a_next = (states[p1] + 1) >> d_next
        out.append((d, g, d_next, a, a_next))
    return out


def check_boundary(negative: str | None) -> int:
    total = 0
    injected = False
    for exponent in (16, 32, 64):
        for offset in (1, 3, 5):
            seed = (1 << exponent) - offset
            for d, g, d_next, a, a_next in visible_n2_triples(seed, 384):
                rhs = 3**d * a + (1 << g) - 1
                if negative == "boundary" and not injected and exponent == 16 and offset == 3:
                    rhs += 1
                    injected = True
                if (1 << (g + d_next)) * a_next != rhs:
                    raise AssertionError(
                        "boundary N2 failure at seed 2^16-3 under injected +1"
                    )
                total += 1
    if negative == "boundary" and not injected:
        raise AssertionError("named boundary control was not reached")
    return total


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--negative-control", choices=("identity", "n1", "boundary")
    )
    args = parser.parse_args()

    windows, forcing, vacuous, gaps = check_n1(args.negative_control)
    quotient = check_quotient_first(args.negative_control)
    boundary = check_boundary(args.negative_control)
    tower_block, t_ratio, o_ratio = check_claimed_tower_limit()
    fixed_k, fixed_value, exact_value = check_author_fixed_point_counterexample()
    counts = Counts(
        windows,
        forcing,
        vacuous,
        gaps,
        quotient,
        boundary,
        tower_block,
        t_ratio,
        o_ratio,
        fixed_k,
        fixed_value,
        exact_value,
    )
    print(
        "PASS MPLUSN N-family exact checks "
        f"n1_windows={counts.n1_windows} forcing={counts.n1_forcing} "
        f"vacuous={counts.n1_vacuous} gap_pairs={counts.n1_gap_pairs} "
        f"quotient_states={counts.quotient_states} "
        f"boundary_triples={counts.boundary_triples} "
        f"tower_block={counts.tower_block} "
        f"t/L={counts.tower_t_over_l} O_t/L={counts.tower_o_over_l} "
        "true_limit=4*log2(3)-5>4/3 (3^12>2^19) "
        f"fixed_point_counterexample=k{counts.fixed_point_k}:"
        f"{counts.fixed_point_value}!={counts.exact_log_value}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
