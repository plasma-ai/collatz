#!/usr/bin/env python3
"""256-bit flint.arb and exact integer verification for L13741.

Verifies:
  1. Clause (a): 256-bit arb certification of 20*eta - 1, 3x - 1 floor,
     cycle-basin floors (3/5 and 1/log_2(22/7)), shifted-interval L13538(c)
     floor at z_*, and k = 2 target Delta(nu_1) < 0.022280.
  2. Clause (a): exact replay of 3x + 5 cycle 19 -> 31 -> 49 -> 76 -> 38 -> 19,
     exact replay of n = 2^L on 3x - 1 (L = 1..40), 1..6 reaching 1 on 3x + 1,
     and 22^3 < 2^5 * 7^3.
  3. Clause (b): exact integer verification of v = 2^(h+1) - 1, h = ceil(3k/log_2 3),
     floor(log_2 v) = h, uncapped T_1^h(v) = 2 * 3^h - 1 >= R^3, and scheduled
     block exit by step h - 1 (T_1^(h-1)(v) = 4 * 3^(h-1) - 1 > 3^h >= H) for
     k = 4..40, plus
     256-bit arb verification of 3/log_2 3 = 1.892789260714372....
"""

from __future__ import annotations

import sys
import time

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def t_map(n: int, carry: int) -> int:
    """Execute one shortcut step T_c(n)."""
    return (3 * n + carry) >> 1 if (n & 1) else n >> 1


def check_clause_a_constants() -> bool:
    """Certify all Clause (a) numerical constants in 256-bit flint.arb."""
    ln2 = arb(2).log()
    sigma = arb(3).log() / ln2
    p = arb(1) / sigma
    q = arb(1) - p
    h2 = -p * (p.log() / ln2) - q * (q.log() / ln2)
    eta = arb(1) - h2
    k_star = arb(1) / (arb(1) - sigma / arb(2))
    kappa = k_star / arb(2)

    def f_rate(r: arb) -> arb:
        return r * ((arb(2) * p).log() / ln2) + (arb(1) - r) * (
            (arb(2) * q).log() / ln2
        )

    target_20 = arb(20) * eta - arb(1)
    floor_m1 = (q.log() / ln2) + arb(19) * ((arb(2) * p).log() / ln2)
    floor_cyc_35 = k_star * f_rate(arb(1) / arb(2)) + (arb(20) - k_star) * f_rate(
        arb(3) / arb(5)
    )
    r_22_7 = arb(1) / ((arb(22) / arb(7)).log() / ln2)
    floor_cyc_227 = k_star * f_rate(arb(1) / arb(2)) + (arb(20) - k_star) * f_rate(
        r_22_7
    )
    z_star = p / q
    d_zstar = ((arb(1) + z_star) / arb(2)).log() / ln2
    g_zstar = (arb(2) * p).log() / ln2
    t_zstar = z_star.log() / ln2
    floor_shifted = arb(20) * g_zstar - kappa * t_zstar
    floor_shifted_alt = (arb(20) - kappa) * t_zstar - arb(20) * d_zstar
    nu1 = arb(5761472256199) / arb(6250000000000)
    delta_2 = arb(2) * eta - (arb(1) - nu1)

    return bool(
        arb('0.000889456233387') < target_20 < arb('0.000889456233388')
        and arb('4.937441899093899') < floor_m1 < arb('4.937441899093900')
        and arb('4.818841679306418') < k_star < arb('4.818841679306419')
        and arb('0.149576377344424') < floor_cyc_35 < arb('0.149576377344425')
        and arb('0.605298774609') < r_22_7 < arb('0.605298774610')
        and arb('0.211804658845508') < floor_cyc_227 < arb('0.211804658845509')
        and arb('4.847136556165791') < floor_shifted < arb('4.847136556165792')
        and abs(floor_shifted - floor_shifted_alt) < arb(10) ** (-50)
        and arb('0.021924506615178') < delta_2 < arb('0.021924506615179')
        and delta_2 < arb('0.022280')
    )


def check_clause_a_replays(quick: bool) -> bool:
    """Replay 3x + 5 cycle 19, 3x - 1 start 2^L, and 3x + 1 floor 7."""
    # Exact 3x + 5 cycle: 19 -> 31 -> 49 -> 76 -> 38 -> 19.
    expected_cycle = [19, 31, 49, 76, 38]
    cur = 19
    odds = 0
    for want in expected_cycle:
        if cur != want:
            return False
        if cur & 1:
            odds += 1
        cur = t_map(cur, 5)
    if cur != 19 or odds != 3 or 19 % 3 == 0:
        return False

    # Exact 3x - 1 start n = 2^L for L = 1..40 (1..20 in quick mode).
    l_max = 20 if quick else 40
    for ell in range(1, l_max + 1):
        cur = 1 << ell
        odd_cnt = 0
        for _ in range(20 * ell):
            if cur & 1:
                odd_cnt += 1
            cur = t_map(cur, -1)
        if odd_cnt != 19 * ell or cur != 1:
            return False

    # Verify 1..6 all reach 1 on 3x + 1 and exact integer inequality 22^3 < 2^5 * 7^3.
    for start in range(1, 7):
        cur = start
        for _ in range(20):
            if cur == 1:
                break
            cur = t_map(cur, 1)
        if cur != 1:
            return False
    return (22**3) < (1 << 5) * (7**3)


def check_clause_b_witness(quick: bool) -> bool:
    """Verify v = 2^(h+1) - 1 witness for k = 4..40 (4..25 in quick mode)."""
    ln2 = arb(2).log()
    sigma = arb(3).log() / ln2
    three_over_sigma = arb(3) / sigma
    if not (arb('1.892789260714372') < three_over_sigma < arb('1.892789260714373')):
        return False
    # Check strictly above L13733(b2)'s alpha_* < 1.44, modified 3/2, and (b3)'s 37/25.
    if not (three_over_sigma > arb(3) / arb(2)):
        return False

    k_max = 25 if quick else 40
    for k in range(4, k_max + 1):
        r_scale = 1 << k
        h_barrier = r_scale**3
        # Exact integer h = ceil(3 k / log_2 3): smallest integer with 3^h >= 2^(3k).
        h = 1
        p3 = 3
        while p3 < h_barrier:
            h += 1
            p3 *= 3
        if not ((p3 // 3) < h_barrier <= p3):
            return False
        v = (1 << (h + 1)) - 1
        # Check exact floor(log_2 v) == h and R^(3/sigma) < v < 4 R^(3/sigma).
        if v.bit_length() - 1 != h:
            return False
        # Exact uncapped h-step replay: every step odd, landing at 2 * 3^h - 1 > H.
        cur = v
        for _ in range(h):
            if (cur & 1) != 1:
                return False
            cur = (3 * cur + 1) >> 1
        if cur != 2 * p3 - 1 or not (cur > p3 >= h_barrier):
            return False
        # The scheduled block freezes at the first value >= H, so it exits by
        # step h - 1: T_1^(h-1)(v) = 4 * 3^(h-1) - 1 > 3^h >= H for h >= 2.
        first_exit = next(
            (j for j in range(h + 1) if ((3**j) << (h + 1 - j)) - 1 >= h_barrier),
            h + 1,
        )
        if h < 2 or 4 * (p3 // 3) - 1 <= p3 or first_exit > h - 1:
            return False
        # Check quarter-power charge positivity: v < R^3 => R^(3/4) - v^(1/4) > 0.
        if not (v < h_barrier):
            return False
        # Verify asymptotic ratio bound v < 4 * 2^h (and 2^h < 3 * R^(3/sigma) since 3^(h-1) < R^3).
        if not ((1 << h) < v < (1 << (h + 1))):
            return False
    return True


def main(argv: list[str] | None = None) -> int:
    """Run the L13741 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13741: physical-shell obstructions to L13709(d) and '
        'post-handoff singleton concentration witness for L13733(a)-(b).'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13741 checks [{"quick" if quick else "full"}, arb prec={ctx.prec}]')

    chk.check(
        'Clause (a): 256-bit arb thresholds (0.000889..., 4.937441..., 0.149576..., 0.211804..., 4.847136..., 0.021924... < 0.022280)',
        check_clause_a_constants(),
    )
    chk.check(
        'Clause (a): exact replays of 3x + 5 cycle 19, 3x - 1 n = 2^L (L <= 40), 1..6 on 3x + 1, and 22^3 < 32 * 7^3',
        check_clause_a_replays(quick),
    )
    chk.check(
        'Clause (b): exact integer verification of v = 2^(h+1) - 1, uncapped T_1^h(v) = 2 * 3^h - 1 > R^3, and scheduled exit by step h - 1 for k = 4..40',
        check_clause_b_witness(quick),
    )

    elapsed = time.time() - t0
    print(f'L13741 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
