#!/usr/bin/env python3
"""Exact integer verification suite for L13763.

Verifies:
  1. Clause (a): Exact e = 2 lossless reduction to e' = 1 on 532 exact (a, b)
     pairs (2 <= a <= 29, 1 <= b <= 19) plus a = 1 ceiling bound on [2, 20].
  2. Clause (b1): Exact N = 87 primitive coprime witness Run(61, 4) -> Run(34, 2)
     (101 shortcut steps, score 95 vs exact M_1(87) = 91) and exhaustive
     scan over 2 <= N <= 94 (30/93 primitive e >= 3 failures, max loss 5 at
     N = 12, 48).
  3. Clause (b2): Primitive witnesses and exact M_1(N) at N = 2795, 5055,
     7567, 27693; in full mode, exhaustive e in {1, 3, 4, 5} census on
     2 <= N <= 4096 (855/4095 failures, cross-checked on [2, 29]) and exact
     unrestricted all-e maxima at N = 2795 (2814 vs 2803), N = 5055 (5077 vs
     5065), and N = 7567 (7591 vs 7579, attained at e = 3).
  4. Clause (c): Exact w-disjoint Bernoulli(2^(-w)) joint laws for d = 1, 2, 3,
     non-disjoint negative control (d = 2, j = 3, 5), and fixed t = 5
     logarithmic competitors through precision k = 150.
  5. Clause (d): 2-adic trichotomy, infinite primitive t = 1, e >= 3 Hensel
     family on 96 pairs, 9,665 rigorous endpoint exclusions, and live
     middle-strip sharpness controls.
"""

from __future__ import annotations

import math
import time
from collections import Counter

from tools import Checker, evidence_parser


def v2(n: int) -> int:
    """Return 2-adic valuation of positive integer n."""
    if n <= 0:
        msg = f'v2 requires positive integer, got {n}'
        raise ValueError(msg)
    return (n & -n).bit_length() - 1


def shortcut_step(x: int) -> int:
    """One step of the shortcut Collatz map T."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def residue(n_cut: int, j: int, e: int, d: int) -> int:
    """Least nonnegative residue [(1 - 2^e) 3^(j - N)]_(2^(j + d + e))."""
    modulus = 1 << (j + d + e)
    return ((1 - (1 << e)) * pow(3, j - n_cut, modulus)) % modulus


def cover(n_cut: int, e: int, d: int) -> bool:
    """Return True iff M_e(n_cut) >= n_cut + d via exact congruence (1)."""
    return any(residue(n_cut, j, e, d) <= (1 << j) for j in range(n_cut))


def verify_run(a: int, e: int, x: int, y: int, t: int) -> bool:
    """Verify Run(a, e) algebraically and step-by-step under T."""
    if not (a >= 1 and e >= 1 and y > 0 and y % 2 == 1 and t > 0 and t % 2 == 1):
        return False
    if x + 1 != (1 << a) * t or (3**a) * t != (1 << e) * y + 1:
        return False
    cur = x
    for _ in range(a):
        if cur % 2 != 1:
            return False
        cur = shortcut_step(cur)
    if cur != (3**a) * t - 1:
        return False
    for _ in range(e):
        if cur % 2 != 0:
            return False
        cur = shortcut_step(cur)
    return cur == y and cur % 2 == 1


def exact_max_two_rise(
    n_cut: int, *, first_fall_one_only: bool
) -> tuple[int, tuple[int, int, int, int, int, int, int, int, int]]:
    """Compute exact M_1(n_cut) or unrestricted M(n_cut) with winning witness."""

    def find_witness(
        score: int,
    ) -> tuple[int, int, int, int, int, int, int, int, int] | None:
        for a in range(1, n_cut + 1):
            j = n_cut - a
            limit = 1 << j
            h = max(1, score - a)
            if first_fall_one_only:
                e_range = (1,)
            else:
                e_range = range(1, j + 1)
            for e in e_range:
                mod = 1 << (e + h)
                r = ((1 - (1 << e)) * pow(3, -a, mod)) % mod
                if r == 0:
                    r = mod
                if r <= limit:
                    peak = (3**a) * r - 1
                    ee = v2(peak)
                    if ee == e:
                        y = peak >> ee
                        bb = v2(y + 1)
                        if a + bb >= score:
                            u = (y + 1) >> bb
                            peak2 = (3**bb) * u - 1
                            ff = v2(peak2)
                            return (
                                a,
                                ee,
                                bb,
                                ff,
                                r,
                                u,
                                (1 << a) * r - 1,
                                y,
                                peak2 >> ff,
                            )
            if not first_fall_one_only:
                # All e > j force the unique candidate t = [3^(-a)]_(2^(j + 1)).
                mod_tail = 1 << (j + 1)
                t_tail = pow(3, -a, mod_tail)
                if t_tail <= limit:
                    peak = (3**a) * t_tail - 1
                    ee = v2(peak)
                    if ee > j:
                        y = peak >> ee
                        bb = v2(y + 1)
                        if a + bb >= score:
                            u = (y + 1) >> bb
                            peak2 = (3**bb) * u - 1
                            ff = v2(peak2)
                            return (
                                a,
                                ee,
                                bb,
                                ff,
                                t_tail,
                                u,
                                (1 << a) * t_tail - 1,
                                y,
                                peak2 >> ff,
                            )
        return None

    lo, hi = 2, 2 * n_cut + 20
    best = None
    while lo <= hi:
        mid = (lo + hi) // 2
        w = find_witness(mid)
        if w is not None:
            best = (mid, w)
            lo = mid + 1
        else:
            hi = mid - 1
    if best is None or find_witness(best[0] + 1) is not None:
        msg = f'exact_max_two_rise failed optimality at N={n_cut}'
        raise RuntimeError(msg)
    return best


def check_clause_a_e2_reduction(chk: Checker) -> None:
    """Verify exact e = 2 lossless reduction on 532 pairs plus a = 1 bound."""
    ok_pairs = True
    tested = 0
    for a in range(2, 30):
        for b in range(1, 20):
            mod = 1 << (b + 2)
            t = ((-3) * pow(3, -a, mod)) % mod
            if t == 0:
                t = mod
            x = (1 << a) * t - 1
            peak = (3**a) * t - 1
            if v2(peak) != 2:
                ok_pairs = False
                break
            y = peak >> 2
            bb = v2(y + 1)
            u = (y + 1) >> bb
            if bb < b or u % 3 != 0:
                ok_pairs = False
                break
            a_p, b_p, u_p = a - 1, bb + 1, u // 3
            x_p = (1 << a_p) * t - 1
            y_p = (1 << b_p) * u_p - 1
            peak_p = (3**a_p) * t - 1
            if not (
                v2(peak_p) == 1
                and (peak_p >> 1) == y_p
                and v2(y_p + 1) == b_p
                and x_p + 1 == (x + 1) // 2
                and a_p + b_p == a + bb
            ):
                ok_pairs = False
                break
            tested += 1

    # Also verify the a = 1, e = 2 bound a + b <= N - 2 < N <= M_1(N) exhaustively for N in [2..20].
    ok_a1 = True
    for n_cut in range(2, 21):
        for t in range(1, (1 << (n_cut - 1)) + 1, 2):
            peak = 3 * t - 1
            if v2(peak) == 2:
                y = peak >> 2
                b = v2(y + 1)
                if 1 + b > n_cut - 2:
                    ok_a1 = False

    chk.check(
        "Clause (a) exact e = 2 lossless reduction to e' = 1 (532 pairs) and a = 1 bound",
        ok_pairs and tested == 532 and ok_a1,
        f'tested={tested}, ok_a1={ok_a1}',
    )


def check_clause_b1_n87_and_small_scan(chk: Checker) -> None:
    """Verify the N = 87 witness and exhaustive N in [2..94] census."""
    src87 = 106989591465286309121097727
    mid87 = 368797823140202235966138515982385151
    dst87 = 89501675494111967229198581577892264580639
    t87 = 46399339
    u87 = 21466858634969815377037653

    n87_ok = (
        verify_run(61, 4, src87, mid87, t87)
        and verify_run(34, 2, mid87, dst87, u87)
        and (1 << 86) < src87 + 1 <= (1 << 87)
        and t87 % 3 != 0
        and math.gcd(t87, u87) == 1
        and u87 % 15 != 0
        and (3**61) * t87 + 15 == (1 << 38) * u87
    )
    b1_87, w1_87 = exact_max_two_rise(87, first_fall_one_only=True)
    ba_87, _ = exact_max_two_rise(87, first_fall_one_only=False)
    n87_ok = (
        n87_ok
        and b1_87 == 91
        and ba_87 == 95
        and w1_87[0] == 42
        and w1_87[2] == 49
        and w1_87[4] == 28450176007399
        and not cover(87, 1, 5)
        and cover(87, 1, 4)
    )
    chk.check(
        'Clause (b1) exact N = 87 primitive coprime witness (101 shortcut steps, 95 vs M_1(87) = 91)',
        n87_ok,
    )

    fail_ns: list[int] = []
    prim_count = 0
    all_e_ge_3 = True
    max_loss = 0
    max_loss_ns: list[int] = []
    key_rows: dict[int, tuple[int, int, int, int, int]] = {}
    for n_cut in range(2, 95):
        b1, _ = exact_max_two_rise(n_cut, first_fall_one_only=True)
        ba, wa = exact_max_two_rise(n_cut, first_fall_one_only=False)
        loss = ba - b1
        if loss > 0:
            fail_ns.append(n_cut)
            a, e, b, f, t, u, x, y, z = wa
            if e < 3 or not (verify_run(a, e, x, y, t) and verify_run(b, f, y, z, u)):
                all_e_ge_3 = False
            if t % 3 != 0 and math.gcd(t, u) == 1 and u % ((1 << e) - 1) != 0:
                prim_count += 1
            if loss > max_loss:
                max_loss = loss
                max_loss_ns = [n_cut]
            elif loss == max_loss:
                max_loss_ns.append(n_cut)
            if n_cut in (2, 12, 30, 48, 87):
                key_rows[n_cut] = (b1, ba, a, e, b)

    scan94_ok = (
        len(fail_ns) == 30
        and prim_count == 30
        and all_e_ge_3
        and max_loss == 5
        and max_loss_ns == [12, 48]
        and key_rows[12] == (13, 18, 12, 4, 6)
        and key_rows[48] == (51, 56, 36, 5, 20)
        and key_rows[87] == (91, 95, 61, 4, 34)
    )
    chk.check(
        'Clause (b1) exhaustive N in [2, 94] scan (30/93 primitive e >= 3 failures, max loss 5 at 12, 48)',
        scan94_ok,
        f'fails={len(fail_ns)}, prim={prim_count}, max_loss={max_loss} at {max_loss_ns}',
    )


def simultaneous(limit: int, e: int, excesses: range) -> dict[int, int]:
    """Bit N marks M_e(N) >= N + d using binary-doubling AND shifts."""
    ds = sorted(excesses)
    max_width = e + ds[-1]
    modulus = 1 << (limit + max_width + 1)
    inv_mod_three = modulus % 3
    marks = dict.fromkeys(ds, 0)
    inverse = 1
    endmask = (1 << (limit + 1)) - 1
    for a in range(1, limit + 1):
        inverse = (inverse + ((-inverse * inv_mod_three) % 3) * modulus) // 3
        word = (1 - (1 << e)) * inverse
        zeros = ~word
        powers = [zeros]
        while (1 << len(powers)) <= max_width:
            half = 1 << (len(powers) - 1)
            powers.append(powers[-1] & (powers[-1] >> half))
        good = -1
        width = 0
        for d in ds:
            rem = e + d - width
            while rem:
                step = rem.bit_length() - 1
                good &= powers[step] >> width
                width += 1 << step
                rem -= 1 << step
            bits = good & ~1
            if (word - 1) % (1 << width) == 0:
                bits |= 1
            marks[d] |= (bits << a) & endmask
    return marks


def exact_m1(n_cut: int, cap_d: int) -> int:
    """Compute exact M_1(n_cut) via iterative mod-2 multiplication by 3."""

    def qualifies(level: int) -> bool:
        top = (1 << (n_cut + level + 2)) - 1
        word = (-pow(3, -n_cut, top + 1)) & top
        boundary = 1
        for _ in range(n_cut):
            if word % (boundary << (level + 1)) <= boundary:
                return True
            boundary <<= 1
            word = (3 * word) & top
        return False

    lo, hi = 0, cap_d + 1
    if qualifies(hi):
        msg = f'cap_d={cap_d} too small for M_1({n_cut})'
        raise RuntimeError(msg)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if qualifies(mid):
            lo = mid
        else:
            hi = mid
    if not (qualifies(lo) and not qualifies(lo + 1)):
        msg = f'exact_m1 failed optimality at N={n_cut}'
        raise RuntimeError(msg)
    return n_cut + lo


def certify_no_higher_all_e(n_cut: int, extra: int) -> bool:
    """Certify M(n_cut) <= n_cut + extra over EVERY first fall e >= 1."""
    d = extra + 1
    modulus = 1 << (3 * n_cut + d + 2)
    inv_mod_three = modulus % 3
    v = 1
    three = 1
    for a in range(1, n_cut + 1):
        three *= 3
        v = (v + ((-v * inv_mod_three) % 3) * modulus) // 3
        j = n_cut - a
        boundary = 1 << j
        top_slice = (v >> j) & 4095
        for e in range(1, j + 1):
            other = (v >> (j - e)) & 4095
            if ((top_slice - other) & 4095) not in (0, 1):
                continue
            full = (v - (v << e)) % (boundary << (e + d))
            if full <= boundary:
                return False
        t_tail = v % (2 * boundary)
        if t_tail <= boundary:
            peak = three * t_tail - 1
            fall = v2(peak)
            b_act = v2((peak >> fall) + 1)
            if fall > j and b_act >= j + d:
                return False
    return True


def check_clause_b2_large_and_census(chk: Checker, *, quick: bool) -> None:
    """Verify large primitive witnesses, [2, 4096] census, and all-e maxima."""
    witnesses = [
        (2795, 1463, 5, 19, 2803, 11),
        (5055, 3402, 5, 22, 5065, 12),
        (7567, 538, 3, 24, 7579, 12),
        (27693, 13359, 4, 24, 27711, 6),
    ]
    wit_ok = True
    for n_cut, a, e, d, expected_m1, expected_gap in witnesses:
        j = n_cut - a
        t = residue(n_cut, j, e, d)
        val = (3**a) * t + (1 << e) - 1
        val_v2 = v2(val)
        u = val >> val_v2
        if not (
            t <= (1 << j)
            and (1 << (n_cut - 1)) < (1 << a) * t <= (1 << n_cut)
            and val_v2 == e + j + d
            and math.gcd(t, u) == 1
            and t % 3 != 0
            and u % ((1 << e) - 1) != 0
        ):
            wit_ok = False
        if not quick or n_cut == 2795:
            m1 = exact_m1(n_cut, d)
            if not (m1 == expected_m1 and (n_cut + d) - m1 == expected_gap):
                wit_ok = False
    chk.check(
        'Clause (b2) primitive coprime witnesses at N = 2795, 5055, 7567, 27693'
        + (
            ' (exact M_1 at 2795 in quick mode)'
            if quick
            else ' & exact M_1(N) at all four'
        ),
        wit_ok,
    )

    if quick:
        # Quick mode still validates simultaneous() against brute force through N = 29.
        ds_q = range(1, 20)
        batches_q = {e: simultaneous(64, e, ds_q) for e in (1, 3, 4, 5)}
        cross_ok = True
        for e, masks in batches_q.items():
            for n_cut in range(2, 30):
                for d in range(1, 14):
                    if n_cut <= 12:
                        brute = any(
                            ((3**a) * t - 1) % (1 << (e + max(1, n_cut + d - a)))
                            == (-(1 << e)) % (1 << (e + max(1, n_cut + d - a)))
                            for a in range(1, n_cut + 1)
                            for t in range(1, (1 << (n_cut - a)) + 1, 2)
                        )
                    else:
                        brute = cover(n_cut, e, d)
                    if bool((masks[d] >> n_cut) & 1) != brute:
                        cross_ok = False
        chk.check(
            'Clause (b2) bit-parallel simultaneous() cross-checked on [2, 29] (quick mode)',
            cross_ok,
        )
        return

    limit = 4096
    ds = range(1, 35)
    batches = {e: simultaneous(limit, e, ds) for e in (1, 3, 4, 5)}
    census_ok = all(masks[34] == 0 for masks in batches.values())
    for e, masks in batches.items():
        for n_cut in range(2, 30):
            for d in range(1, 14):
                if n_cut <= 12:
                    brute = any(
                        ((3**a) * t - 1) % (1 << (e + max(1, n_cut + d - a)))
                        == (-(1 << e)) % (1 << (e + max(1, n_cut + d - a)))
                        for a in range(1, n_cut + 1)
                        for t in range(1, (1 << (n_cut - a)) + 1, 2)
                    )
                else:
                    brute = cover(n_cut, e, d)
                if bool((masks[d] >> n_cut) & 1) != brute:
                    census_ok = False
    histogram: Counter[int] = Counter()
    best_pair = (0, -1)
    for n_cut in range(2, limit + 1):
        maxima = {
            e: max((d for d in ds if (masks[d] >> n_cut) & 1), default=0)
            for e, masks in batches.items()
        }
        gap = max(maxima.values()) - maxima[1]
        histogram[gap] += 1
        if gap > best_pair[1]:
            best_pair = (n_cut, gap)
    expected_hist = {
        0: 3240,
        1: 370,
        2: 220,
        3: 120,
        4: 78,
        5: 29,
        6: 22,
        7: 9,
        8: 2,
        9: 3,
        11: 2,
    }
    census_ok = (
        census_ok
        and dict(sorted(histogram.items())) == expected_hist
        and best_pair == (2795, 11)
        and (4095 - histogram[0]) == 855
    )
    chk.check(
        'Clause (b2) exhaustive [2, 4096] census for e in {1, 3, 4, 5} (855 failures, 3240 ties)',
        census_ok,
        f'hist={dict(sorted(histogram.items()))}',
    )

    all_e_ok = (
        certify_no_higher_all_e(2795, 19)
        and certify_no_higher_all_e(5055, 22)
        and certify_no_higher_all_e(7567, 24)
    )
    chk.check(
        'Clause (b2) exact unrestricted all-e maxima at N = 2795 (2814), N = 5055 (5077), N = 7567 (7591)',
        all_e_ok,
    )


def check_clause_c_density_and_t5(chk: Checker) -> None:
    """Verify exact w-disjoint Bernoulli laws, non-disjoint control, and t = 5 lifts."""
    joint_ok = True
    for d in range(1, 4):
        width = d + 1
        js = (3, 3 + width, 3 + 2 * width)
        period = 1 << (js[-1] + width - 2)
        counts = Counter(
            tuple(residue(n_cut, j, 1, d) <= (1 << j) for j in js)
            for n_cut in range(period, 2 * period)
        )
        for mask in range(8):
            pattern = tuple(bool((mask >> i) & 1) for i in range(3))
            if counts[pattern] * (1 << (3 * width)) != period * (
                ((1 << width) - 1) ** (3 - sum(pattern))
            ):
                joint_ok = False

    # Negative control: non-w-separated indices j1 = 3, j2 = 5 at d = 2 (w = 3) fail independence.
    neg_period = 1 << (5 + 3 - 2)
    neg_counts = Counter(
        (residue(n_cut, 3, 1, 2) <= 8, residue(n_cut, 5, 1, 2) <= 32)
        for n_cut in range(neg_period, 2 * neg_period)
    )
    neg_ok = neg_counts[(True, True)] == 0 and neg_period == 64

    # Fixed t = 5 Hensel competitors through precision k = 150.
    t5_ok = True
    a = 1
    for k in range(3, 151):
        mod = 1 << k
        if (5 * pow(3, a, mod) + 1) % mod != 0:
            a += 1 << (k - 3)
        if not (0 < a < (1 << (k - 2)) and (5 * pow(3, a, mod) + 1) % mod == 0):
            t5_ok = False
        if k >= 5 and residue(a + 3, 3, 1, k - 4) > 8:
            t5_ok = False

    chk.check(
        'Clause (c) exact w-disjoint Bernoulli(2^(-w)) laws (d = 1, 2, 3), non-disjoint control, and t = 5 lifts (k <= 150)',
        joint_ok and neg_ok and t5_ok,
        f'neg_TT={neg_counts[(True, True)]}',
    )


def dlog3_mod_2pow(target: int, k: int) -> int:
    """Compute unique a in [0, 2^(k - 2) - 1] with 3^a == target (mod 2^k)."""
    if k < 3 or (target % 8) not in (1, 3):
        msg = f'invalid dlog3_mod_2pow inputs target={target}, k={k}'
        raise ValueError(msg)
    a = 0 if (target % 8 == 1) else 1
    for j in range(1, k - 2):
        mod = 1 << (j + 3)
        if pow(3, a, mod) != (target % mod):
            a += 1 << j
    return a


def check_clause_d_hensel_and_strip(chk: Checker) -> None:
    """Verify 2-adic trichotomy, infinite t = 1 family, and 9,665 endpoint exclusions."""
    trichotomy_ok = all(((3**a) + 1) % 8 in (2, 4) for a in range(1, 100))
    trichotomy_ok = trichotomy_ok and all(((1 << e) - 1) % 8 == 7 for e in range(3, 50))
    trichotomy_ok = trichotomy_ok and all((3**k) % 8 in (1, 3) for k in range(50))

    fam_ok = True
    fam_count = 0
    for e in (3, 4, 5, 6):
        for b in range(2, 26):
            k = e + b
            target = (1 - (1 << e)) % (1 << k)
            a = dlog3_mod_2pow(target, k)
            if not (
                a > 0
                and a % 2 == 0
                and a < (1 << (k - 2))
                and pow(3, a, 1 << k) == target
                and (pow(3, a, 1 << k) - 1) % (1 << (e + 1)) == (1 << e)
            ):
                fam_ok = False
            if a <= 2000:
                peak = (3**a) - 1
                if v2(peak) != e:
                    fam_ok = False
                y = peak >> e
                bb = v2(y + 1)
                u = (y + 1) >> bb
                if bb < b or u % ((1 << e) - 1) == 0:
                    fam_ok = False
            fam_count += 1

    excl_ok = True
    excl_cases = 0
    for e in range(3, 10):
        c = (1 << e) - 1
        n_lift = 0
        for k in range(3, e + 61):
            mod_k = 1 << k
            if pow(3, n_lift, mod_k) != (-c) % mod_k:
                n_lift += 1 << (k - 3)
            if pow(3, n_lift, mod_k) != (-c) % mod_k:
                excl_ok = False
            b = k - e
            if b < 1:
                continue
            for j in range(min(n_lift, k)):
                mod = 1 << min(k, j + b + 1)
                if max(3**j, c << j) < mod:
                    if residue(n_lift, j, 1, b) <= (1 << j):
                        excl_ok = False
                    excl_cases += 1

    # Valuation-vs-divisibility control at N = 12, e = 4, b = 1 (actual rise 6) and live middle-strip sharpness controls.
    ctrl_ok = (
        ((3**12 + 15) // (1 << 5)) % 2 == 0
        and pow(3, 46, 1 << 8) == (-7) % (1 << 8)
        and residue(46, 35, 1, 5) <= (1 << 35)
        and pow(3, 1198, 1 << 13) == (-7) % (1 << 13)
        and residue(1198, 1090, 1, 10) <= (1 << 1090)
    )
    chk.check(
        'Clause (d) 2-adic trichotomy, 96 primitive t = 1 Hensel witnesses, 9,665 exclusions, and middle-strip controls',
        trichotomy_ok
        and fam_ok
        and fam_count == 96
        and excl_ok
        and excl_cases == 9665
        and ctrl_ok,
        f'fam={fam_count}, exclusions={excl_cases}',
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13763 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13763: e = 2 lossless reduction, primitive e >= 3 obstructions, density-1 e = 1 excess, and Hensel strip.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13763 checks [{"quick" if quick else "full"}]')

    check_clause_a_e2_reduction(chk)
    check_clause_b1_n87_and_small_scan(chk)
    check_clause_b2_large_and_census(chk, quick=quick)
    check_clause_c_density_and_t5(chk)
    check_clause_d_hensel_and_strip(chk)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
