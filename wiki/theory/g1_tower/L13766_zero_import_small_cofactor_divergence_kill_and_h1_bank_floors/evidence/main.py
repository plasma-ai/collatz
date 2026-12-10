#!/usr/bin/env python3
"""Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite for L13766."""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from flint import arb, ctx

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

from pair_cert import D_RESTART, MU, U, verify_pair_certificate  # noqa: E402

from tools import Checker, evidence_parser  # noqa: E402

ctx.prec = 256
LN2 = arb(2).log()
TH = arb(3).log() / LN2


def ball(q: F) -> arb:
    """Convert an exact Fraction to a 256-bit flint.arb ball."""
    return arb(q.numerator) / q.denominator


def check_true_trough_and_margins(chk: Checker, quick: bool) -> None:
    """Verify local true-trough arithmetic, determinant signs, and all four margin identities."""

    def depth(x: int) -> int:
        return (x & -x).bit_length() - 1

    def run(
        x: int,
    ) -> tuple[tuple[int, int, int, int, int, int, F, int] | None, bool]:
        d = depth(x + 1)
        a = (x + 1) >> d
        peak = 2 * (3 ** (d - 1)) * a - 1
        y = peak
        s = n = acc = 0
        while True:
            e = depth(3 * y + 1)
            nxt = (3 * y + 1) >> e
            acc = 3 * acc + (1 << s)
            s += e
            n += 1
            if not (e >= 2 and nxt <= y and 3**n + acc <= (1 << s)):
                return None, False
            y = nxt
            if y == 1:
                return None, True
            if y % 4 == 3:
                break
        u = depth(y + 1) - 1
        m_exp, l_exp = d - 1 + n, u + s
        b = (y + 1) >> (u + 1)
        c = (1 << l_exp) * b - (3**m_exp) * a
        f_rat = F(2 * c, 1 << s)
        ok = (
            0 < c < (1 << s)
            and (1 << s) * y == (3**n) * peak + acc
            and F(1, 4) <= f_rat < 2
        )
        return (y, a, b, c, l_exp, m_exp, F(c, (1 << l_exp) * b), n), ok

    limit = 4003 if quick else 40003
    direction = [0, 0, 0]
    multi = False
    all_ok = True
    for x in range(3, limit, 4):
        h_run, ok1 = run(x)
        if not ok1:
            all_ok = False
            break
        if h_run is None:
            continue
        y, a, b, c, l_exp, m_exp, r0, n0 = h_run
        j_run, ok2 = run(y)
        if not ok2:
            all_ok = False
            break
        if j_run is None:
            continue
        _z, bb, _f, k_c, l1, m1, r1, v1 = j_run
        delta = b * c * (3 ** max(m1 - m_exp, 0)) - a * k_c * (3 ** max(m_exp - m1, 0))
        sign = int(delta > 0) - int(delta < 0)
        direction[sign + 1] += 1
        if not (
            b == bb
            and sign == int(r0 > r1) - int(r0 < r1)
            and delta % (1 << min(l_exp, l1)) == 0
        ):
            all_ok = False
            break
        if delta > 0 and not (
            (1 << min(l_exp, l1)) <= delta <= b * c * (3 ** max(m1 - m_exp, 0))
        ):
            all_ok = False
            break
        multi |= (n0 + v1) >= 4

    r195, ok195 = run(195)
    r55, ok55 = run(55)
    zero_ctrl = (
        ok195
        and ok55
        and r195 is not None
        and r55 is not None
        and r195[0] == 55
        and r55[0] == 47
        and r195[6] == r55[6] == F(1, 64)
    )
    chk.check(
        f'True-trough runs and signed determinant over [3, {limit}) (signs {direction}) with 195->55->47 zero control',
        all_ok and all(direction) and multi and zero_ctrl,
    )

    # All four unnormalized margin identities verified as exact multilinear polynomials.
    poly_ok = True
    for th, h, x_v, y_v, a, b, c, v, w, e0, e1 in product((0, 1), repeat=11):
        m0 = h - a - 1 + v
        m1 = x_v - b - 1 + w
        s0 = h + (th - 1) * (h - a - 1) - x_v + th * v + e0
        s1 = x_v + (th - 1) * (x_v - b - 1) - y_v + th * w + e1
        l0 = x_v - b - 1 + s0
        l1 = y_v - c - 1 + s1
        vals = (
            th * (h - a + v - w) - (th - 1) * x_v - (2 - th) * b - 1,
            x_v - 2 * b - 1,
            x_v - a - c - 1 + e1 - e0,
            (1 + th) * x_v
            - th * h
            - th * b
            + (th - 1) * a
            - c
            - 1
            - th * (v - w)
            + e1
            - e0,
        )
        for lhs, expected in zip(
            (
                l0 - b - s0 - th * (m1 - m0),
                l0 - b - s0,
                l1 - b - s0 - th * (m1 - m0),
                l1 - b - s0,
            ),
            vals,
        ):
            if lhs != expected:
                poly_ok = False
                break
        if not poly_ok:
            break
    chk.check(
        'All four unnormalized two-hop margin identities (2,048 Boolean evaluations)',
        poly_ok,
    )


def check_clause_a_transport(chk: Checker, quick: bool) -> None:
    """Verify Clause (a): 32,768 direct pair-weight inequalities and empirical orbit segments."""
    total, cuts = verify_pair_certificate()
    chk.check(
        f'Clause (a) 32x32 positive-int pair_weights, clock guards, and {total} triples ({cuts} determinant cuts)',
        total == 32768 and cuts == 5042,
    )

    # Empirical stress check of eq. (7) on arbitrary finite ordinary-start segments.
    def ordinary_starts(x0: int, max_starts: int) -> list[int]:
        starts = []
        x = x0
        while len(starts) < max_starts:
            starts.append(x)
            if x == 1:
                if len(starts) >= 5:
                    break
                x = 1
                continue
            d = ((x + 1) & -(x + 1)).bit_length() - 1
            m = (x + 1) >> d
            ev = (3**d) * m - 1
            g = (ev & -ev).bit_length() - 1
            x = ev >> g
        return starts

    seeds = [1, 3, 5, 7, 27, 31, 195, (1 << 500) - 1]
    seeds.extend(range(9, 101 if quick else 401, 2))
    seg_count = 0
    emp_ok = True
    restart = arb(1585000) / arb(73)
    d_fac = ball(D_RESTART)
    mu_a = ball(MU)
    for x0 in seeds:
        st = ordinary_starts(x0, 25 if quick else 40)
        hs = [arb(v + 1).log() / LN2 for v in st]
        for i in range(len(hs)):
            base = hs[i].max(restart)
            for n in range(len(hs) - i):
                seg_count += 1
                if not bool(hs[i + n] <= d_fac * (mu_a**n) * base):
                    emp_ok = False
                    break
            if not emp_ok:
                break
        if not emp_ok:
            break
    chk.check(
        f'Clause (a) empirical 1.46 ordinary-clock transport across {seg_count} finite Collatz segments',
        emp_ok,
    )


def check_clause_b_small_cofactors(chk: Checker) -> None:
    """Verify Clause (b): small-cofactor recurrence constants, A <= 1/50 kill, and monotone A <= 1/4 kill."""
    rec_ok = True
    for a_cap, q_cap in [
        (F(1, 50), F(1)),
        (F(1, 10), F('1.05247')),
        (F(1, 4), F('1.18386')),
    ]:
        b_val = U**2 / (1 + U - 2 * U * a_cap)
        e_val = U * (1 - a_cap) - (U - 1 + (2 - U) * a_cap) * U
        if not (
            e_val > 0
            and U**3 / e_val < 50
            and U**2 / e_val < 50
            and U / (1 - 2 * a_cap) < 50
            and U * a_cap / (1 - U * a_cap) <= b_val
            and 2 * U / (1 - U * a_cap) < 50
            and b_val <= q_cap * q_cap
            and U * (2 + U) / (1 + U - 2 * U * a_cap) < 50
            and b_val + 2 < 5
        ):
            rec_ok = False

    b50 = U**2 / (1 + U - 2 * U * F(1, 50))
    b10 = U**2 / (1 + U - 2 * U * F(1, 10))
    b4 = U**2 / (1 + U - 2 * U * F(1, 4))
    a_star = (1 + U - U**2) / (2 * U)
    exact_rats = (
        b50 == F(100489, 100864)
        and b50 < 1
        and b10 == F(100489, 90720)
        and b4 == F(100489, 71700)
        and F('0.022957') < a_star < F('0.022958')
        and a_star > F(1, 50)
    )
    alpha5 = arb(3).log() / (LN2 + arb(3).log())
    d1_ok = bool(alpha5 > arb(613147) / arb(1000000)) and bool(alpha5 > arb(1) / arb(2))
    a_q = F(1, 4)
    mono_ok = (1 - a_q * U) * (1 - a_q) - a_q > F(1, 5) and U * (1 - a_q) - (
        U - 1 + (2 - U) * a_q
    ) * U > F(9, 100)
    chk.check(
        'Clause (b) small-cofactor recurrence (1.18386 / 1.05247 / 1), exact A_* cutoff, depth-1 floor, and monotone A<=1/4 margins',
        rec_ok and exact_rats and d1_ok and mono_ok,
    )


def check_clause_c_mixed_h1_and_ramps(chk: Checker) -> None:
    """Verify Clauses (c1)-(c5): H1 bands, L13755(a3) >23% floor, W1-W4 / paired / jitter floors, and L13748(a)."""
    k_coef = (TH - 1) / TH

    # (c2) Mixed H1 pd-anchor clock-variation bands (8 corners each).
    band_ok = True
    min_slacks = []
    for delta, a_cap in [(F(1, 20), F(1, 10)), (F(1, 5), F(1, 200))]:
        z = a_cap / (1 - a_cap)
        base0 = ball(F(2, 5)) - k_coef + (TH - 1) * ball(F(2, 5) / (1 + delta))
        base1 = (ball(F(2, 5)) - k_coef) * ball(1 - delta) + (TH - 1) * ball(F(2, 5))
        best = arb(1)
        for h0, h1, h2 in product(
            (F(0), z / (1 - delta)), (F(0), z), (F(0), z * (1 + delta))
        ):
            e0 = base0 + k_coef * ball(h0) + (1 - k_coef) * ball(h1)
            e1 = base1 + k_coef * ball(h1) + (1 - k_coef) * ball(h2)
            ub = ball(delta + max(2 * h1, h0 + h2) + F(1, 1000))
            if not (bool(e0 > ub) and bool(e1 > ub)):
                band_ok = False
            best = best.min(
                (e0 - ball(delta + max(2 * h1, h0 + h2))).min(
                    e1 - ball(delta + max(2 * h1, h0 + h2))
                )
            )
        min_slacks.append(best)
    chk.check(
        'Clause (c2) mixed H1 clock bands (1/20, 1/10) and (1/5, 1/200) across all 8 affine corners',
        band_ok
        and bool(min_slacks[0] > arb(1231) / arb(100000))
        and bool(min_slacks[1] > arb(1492) / arb(100000)),
    )

    # (c3) L13755(a3) >23% cofactor floor (guarded j=2 and unguarded j=1) + exact integer triples near d1 = 10^6.
    b23 = F(23, 77)
    c3_corner_ok = True
    c3_min = arb(1)
    for h0, h1, h2 in product(
        (F(0), b23 * F(953, 1000)), (F(0), b23), (F(0), b23 * F(1051, 1000))
    ):
        e0 = (
            arb(1)
            - k_coef * ball(F(5, 2))
            + (TH - 1) * ball(F(95, 100))
            + k_coef * ball(h0)
            + (1 - k_coef) * ball(h1)
        )
        e1 = (
            (arb(1) - k_coef * ball(F(5, 2))) * ball(F(105, 100))
            + (TH - 1)
            + k_coef * ball(h1)
            + (1 - k_coef) * ball(h2)
        )
        ub = ball(max(2 * h1, F(132, 1000) + h0 + h2) + F(1, 10**6))
        if not (bool(e0 > ub) and bool(e1 > ub)):
            c3_corner_ok = False
        c3_min = c3_min.min(
            (e0 - ball(max(2 * h1, F(132, 1000) + h0 + h2))).min(
                e1 - ball(max(2 * h1, F(132, 1000) + h0 + h2))
            )
        )

    # Check exact boundary triples near d1 = 10^6 for both j=1 and j=2.
    boundary_ok = F(5, 2) * (F(1051, 1000) - 1) + F(3, 1000) < F(132, 1000) and F(
        5, 2
    ) * F(5, 100) > F(3, 1000)
    first_d1 = None
    triples_checked = 0
    for d0 in range(952380, 952420):
        d1 = (21 * d0 + 19) // 20
        if d1 < 10**6:
            continue
        if first_d1 is None:
            first_d1 = d1
        d2 = (21 * d1 + 19) // 20
        for j_guard in (1, 2):
            g0 = (3 * d1) // 2 - j_guard * math.isqrt(d0 - 1) - j_guard
            g1 = (3 * d2) // 2 - j_guard * math.isqrt(d1 - 1) - j_guard
            l0, l1 = g0 + d1, g1 + d2
            if not (
                F(95, 100) <= F(d0, d1) <= F(953, 1000)
                and F(105, 100) <= F(d2, d1) <= F(1051, 1000)
                and 0 <= F(5, 2) * d1 - l0 <= F(3, 1000) * d1
                and 0 <= F(5, 2) * d2 - l1 <= F(3, 1000) * d1
                and 0 < l1 - l0 < F(132, 1000) * d1
            ):
                boundary_ok = False
            triples_checked += 1
    irr_ok = F(8, 5) > U and F(3, 5) * U < 1
    chk.check(
        f'Clause (c3) L13755(a3) >23% floor (8 corners + {triples_checked} guarded/unguarded boundary triples, first d1={first_d1}) and L13748(d) drift',
        c3_corner_ok
        and bool(c3_min > arb(75) / arb(10000))
        and boundary_ok
        and first_d1 == 1000001
        and irr_ok,
    )

    # (c4) Algebraic ramp guards + exact constructive double-hop followers across W1-W4, paired tapes, and jitter ramp.
    ramp_guards = (2**3 - 1 == 7) and (F(1584962, 10**6) - F(158, 100) > F(49, 10000))
    constructed = 0
    construct_ok = True

    def replay_double_hop(depths: list[int], words: list[str], mixed: bool) -> bool:
        bridges = []
        for idx, word in enumerate(words):
            c_val = 0
            for pos, ch in enumerate(word):
                c_val = 3 * c_val if ch == '1' else c_val + (1 << pos)
            l_val = len(word) + depths[idx + 1]
            m_val = depths[idx] + word.count('1')
            bridges.append((l_val, m_val, c_val))
        (l0, m0, c0), (l1, m1, c1) = bridges
        mod = 1 << (l0 + l1 + 1)
        a_bank = (
            ((1 << (l0 + l1)) - (3**m1) * c0 - (1 << l0) * c1)
            * pow(3 ** (m0 + m1), -1, mod)
        ) % mod
        if a_bank % 2 != 1:
            return False
        b_bank, rem0 = divmod((3**m0) * a_bank + c0, 1 << l0)
        end_bank, rem1 = divmod((3**m1) * b_bank + c1, 1 << l1)
        if rem0 != 0 or rem1 != 0 or b_bank % 2 != 1 or end_bank % 2 != 1:
            return False
        state = (1 << depths[0]) * a_bank - 1
        for idx, word in enumerate(words):
            for ch in '1' * depths[idx] + word:
                if state % 2 != int(ch):
                    return False
                state = (3 * state + 1) // 2 if state % 2 else state // 2
        if state + 1 != (1 << depths[2]) * end_bank:
            return False
        x_int = (2 ** max(l0 - l1, 0)) * (3 ** max(m1 - m0, 0)) * b_bank * b_bank
        y_int = (2 ** max(l1 - l0, 0)) * (3 ** max(m0 - m1, 0)) * a_bank * end_bank
        r0_f, r1_f = F(c0, b_bank << l0), F(c1, end_bank << l1)
        if not (
            x_int * (1 - r0_f) == y_int * (1 - r1_f)
            and abs(x_int - y_int) <= max(x_int * r0_f, y_int * r1_f)
        ):
            return False
        h0_a = arb(a_bank).log() / LN2
        h1_a = arb(b_bank).log() / LN2
        if mixed:
            return bool(h1_a > depths[1] - (TH - 1) - 3 * TH) and bool(
                h0_a > (2 - TH) * depths[1] + len(words[0]) - TH - (TH - 1) - 1
            )
        return bool(h1_a > depths[1] - TH * (depths[1] - depths[0])) and bool(
            h0_a > (2 - TH) * depths[1] + len(words[0]) - 1
        )

    # 32 paired-orientation & perturbed jitter-ramp double hops.
    for start in (1000, 1001):
        for bits in product((0, 1), repeat=3):
            gap = start // 2
            if start % 2 == 0:
                p_words = ['0' * (gap + bits[0]), '0' * (gap + 1 - bits[0])]
            else:
                p_words = ['0' * (gap + 1 - bits[0]), '0' * (gap + 1 + bits[1])]
            if not replay_double_hop([start, start + 1, start + 2], p_words, False):
                construct_ok = False
            constructed += 1
            j_depths = [64 + 2 * (500 + idx) + b for idx, b in enumerate(bits)]
            j_words = ['0' * (524 + idx) + '010' for idx in range(2)]
            if not replay_double_hop(j_depths, j_words, True):
                construct_ok = False
            constructed += 1

    # Constructive W1, W2, all 3 W3 step patterns (flat, step1, step2), and W4 at d0 = 1000.
    w_cases = [
        ([1000, 1001, 1002], ['0' * 500, '0' * 500]),  # W1
        ([1000, 1001, 1002], ['0' * 580, '0' * 580]),  # W2
        ([1000, 1000, 1000], ['0' * 500, '0' * 500]),  # W3 flat
        ([1000, 1000, 1001], ['0' * 500, '0' * 500]),  # W3 step2
        ([1000, 1001, 1001], ['0' * 500, '0' * 500]),  # W3 step1
        ([1000, 1001, 1002], ['0', '0']),  # W4
    ]
    for depths, words in w_cases:
        if not replay_double_hop(depths, words, False):
            construct_ok = False
        constructed += 1

    chk.check(
        f'Clause (c4) ramp guards and {constructed} exact constructive double hops (32 paired/jitter + 6 W1-W4 patterns)',
        ramp_guards and construct_ok and constructed == 38,
    )

    # (c5) Evertse-free L13748(a) dyadic-shell counts and exact critical threshold B < 1.6622868846...
    shell_ok = (5**40 < (2**55) * (3**24)) and (3**24 < 2**39)
    b_crit = arb(2) - (TH - 1) * (arb(5) / (2 * TH) - 1)
    crit_ok = bool(ball(F('1.6622868846')) < b_crit < ball(F('1.6622868847')))
    chk.check(
        'Clause (c5) dyadic-shell integer bounds (5^40 < 2^55 3^24, 3^24 < 2^39) and critical B in (1.6622868846, 1.6622868847)',
        shell_ok and crit_ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13766 verification suite."""
    parser = evidence_parser(
        'Verification suite for L13766 (zero-import two-hop determinant theorems).'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)
    chk = Checker()
    t0 = time.time()
    print(f'L13766 checks [{"quick" if quick else "full"}]')
    check_true_trough_and_margins(chk, quick)
    check_clause_a_transport(chk, quick)
    check_clause_b_small_cofactors(chk)
    check_clause_c_mixed_h1_and_ramps(chk)
    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
