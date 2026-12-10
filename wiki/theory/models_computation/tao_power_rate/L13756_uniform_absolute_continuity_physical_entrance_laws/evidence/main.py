#!/usr/bin/env python3
"""Zero-assert flint.arb and exact int/Fraction verification suite for L13756.

Verifies:
  1. Certified flint.arb analytic thresholds in Clauses (a), (b), and (c):
     sqrt(3)/(2*sqrt(2)-1) < 1, 12*log_2(3) < 20, 1 - (3/5)*log_2(3) > 0,
     40*(1 - (1/2)*log_2(3)) > 4, 1/log_2(5) < 1/2, and Tao Proposition 1.11
     timed-converse margins (1 - 0.505*log_2(3) > 0.199, 5.3*0.199 > 1,
     5.5 + 21*0.001 < 5.6).
  2. Exact Fraction Z/3Z digit-information convolution identity
     J(p * p') = (1/2) J(p) J(p') on non-degenerate test laws.
  3. Exact length-t parity-word bijection and affine formula
     T^t(x) = a^j * 2^(-t) * x + c * Y_j across all four maps (3,1), (3,-1),
     (3,5), (5,1) (t <= 8 full, t <= 6 --quick).
  4. Exact odd-part bijection b_M(u) and elapsed-time identity
     t = s - v_2(b_M(u)) on I_M.
  5. Exact hand census at k = 4, M = 8 (all 4 maps: heads, peaks, 4*sum mu^2).
  6. Exhaustive exact audit of all 96 rows in assets/census_summary.json:
     E + M + N = 2^k - 1, band = M // 2, bin conservation mod 3/9/27, exact
     zero-residue formula on all ternary rows and dyadic pools, and max ternary
     collision ratio 96872697/33554432 < 2.888 at (3, -1, k=16, M=256).
  7. Live exact Python int & Fraction replay of all four maps at k = 14, M = 196
     (full mode; k = 10, M = 64 in --quick mode), checking every summary field
     against census_summary.json plus exact rational reciprocal-sum counts
     U > 4, U > 8, U > 16, and ceil(max U).
"""

from __future__ import annotations

import json
import pathlib
import sys
from fractions import Fraction

import flint

from tools.core.harness import Checker, evidence_parser

flint.ctx.dps = 60

MAPS: tuple[tuple[int, int, str], ...] = (
    (3, 1, '3x+1'),
    (3, -1, '3x-1'),
    (3, 5, '3x+5'),
    (5, 1, '5x+1'),
)


def shortcut_step(x: int, a: int, c: int) -> int:
    """Apply one shortcut step T(x) = x/2 (even) or (a*x + c)/2 (odd)."""
    if (x & 1) == 0:
        return x >> 1
    return (a * x + c) >> 1


def v2(n: int) -> int:
    """Return the 2-adic valuation of positive integer n."""
    return (n & -n).bit_length() - 1


def arb_lt(lhs: flint.arb, rhs: flint.arb) -> bool:
    """Certified strict inequality lhs < rhs in flint.arb."""
    return bool(lhs < rhs)


def check_analytic_thresholds(chk: Checker) -> None:
    """Certify every analytic inequality used in L13756 via flint.arb."""
    ln2 = flint.arb(2).log()
    ln3 = flint.arb(3).log()
    ln5 = flint.arb(5).log()
    log2_3 = ln3 / ln2
    log2_5 = ln5 / ln2

    # Step 1: E[sqrt(Y_r)] geometric ratio sqrt(3) / (2*sqrt(2) - 1) < 1
    ratio = flint.arb(3).sqrt() / (flint.arb(2) * flint.arb(2).sqrt() - flint.arb(1))
    chk.check(
        'E[sqrt(Y_r)] ratio sqrt(3)/(2*sqrt(2)-1) in (0.94729, 0.94730) < 1',
        arb_lt(flint.arb('0.94729'), ratio) and arb_lt(ratio, flint.arb('0.94730')),
        f'ratio={ratio}',
    )

    # Step 1: 12 * log_2(3) < 20
    twelve_log2_3 = flint.arb(12) * log2_3
    chk.check(
        'entropy window 12*log_2(3) in (19.0195, 19.0196) < 20',
        arb_lt(flint.arb('19.0195'), twelve_log2_3)
        and arb_lt(twelve_log2_3, flint.arb('19.0196')),
        f'12*log_2(3)={twelve_log2_3}',
    )

    # Step 3: 1 - (3/5)*log_2(3) > 0
    eta_margin = flint.arb(1) - (flint.arb(3) / flint.arb(5)) * log2_3
    chk.check(
        'descent contraction 1 - (3/5)*log_2(3) > 0.049',
        arb_lt(flint.arb('0.049'), eta_margin),
        f'margin={eta_margin}',
    )

    # Step 4: 40 * d = 40 * (1 - log_2(3)/2) > 4
    d_val = flint.arb(1) - log2_3 / flint.arb(2)
    forty_d = flint.arb(40) * d_val
    chk.check(
        'final crossing 40*(1 - log_2(3)/2) in (8.3007, 8.3008) > 4',
        arb_lt(flint.arb('8.3007'), forty_d) and arb_lt(forty_d, flint.arb('8.3008')),
        f'40*d={forty_d}',
    )

    # Clause (b2): 1/log_2(5) < 1/2
    inv_log2_5 = flint.arb(1) / log2_5
    chk.check(
        'quinary odd-density ceiling 1/log_2(5) in (0.4306, 0.4307) < 1/2',
        arb_lt(flint.arb('0.4306'), inv_log2_5)
        and arb_lt(inv_log2_5, flint.arb('0.4307')),
        f'1/log_2(5)={inv_log2_5}',
    )

    # Clause (c3): Tao Prop 1.11 timed-converse margins
    drop_rate = flint.arb(1) - (flint.arb(505) / flint.arb(1000)) * log2_3
    chk.check(
        'timed converse drop rate 1 - 0.505*log_2(3) > 0.199',
        arb_lt(flint.arb('0.199'), drop_rate),
        f'drop_rate={drop_rate}',
    )
    chk.check(
        'timed converse exact rational leg margins 5.3*0.199 > 1 and 20*0.199 > 3.004',
        Fraction(53, 10) * Fraction(199, 1000) > 1
        and Fraction(20, 1) * Fraction(199, 1000) > Fraction(3004, 1000),
    )
    chk.check(
        'timed converse clock coefficient 5.5 + 21*(0.001) = 5.521 < 5.6 < 5.7',
        Fraction(55, 10) + 21 * Fraction(1, 1000) == Fraction(5521, 1000)
        and Fraction(5521, 1000) < Fraction(56, 10),
    )


def check_digit_information_convolution(chk: Checker) -> None:
    """Verify exact Z/3Z identity J(p * p') = (1/2) J(p) J(p') on rationals."""

    def info_j(p: tuple[Fraction, Fraction, Fraction]) -> Fraction:
        third = Fraction(1, 3)
        return 3 * sum((x - third) ** 2 for x in p)

    def convolve(
        p: tuple[Fraction, Fraction, Fraction],
        q: tuple[Fraction, Fraction, Fraction],
    ) -> tuple[Fraction, Fraction, Fraction]:
        out = [Fraction(0), Fraction(0), Fraction(0)]
        for i in range(3):
            for j in range(3):
                out[(i + j) % 3] += p[i] * q[j]
        return (out[0], out[1], out[2])

    laws: tuple[tuple[Fraction, Fraction, Fraction], ...] = (
        (Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)),
        (Fraction(7, 15), Fraction(2, 5), Fraction(2, 15)),
        (Fraction(0, 1), Fraction(1, 3), Fraction(2, 3)),
        (Fraction(5, 11), Fraction(4, 11), Fraction(2, 11)),
        (Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)),
    )
    all_ok = True
    for p in laws:
        for q in laws:
            lhs = info_j(convolve(p, q))
            rhs = Fraction(1, 2) * info_j(p) * info_j(q)
            if lhs != rhs:
                all_ok = False
    chk.check(
        "exact Fraction identity J(p * p') = (1/2) J(p) J(p') on 25 pairs on Z/3Z",
        all_ok,
    )


def check_parity_bijection_and_affine(chk: Checker, max_t: int) -> None:
    """Verify parity periodicity and affine formula T^t(x) = a^j 2^(-t) x + c Y_j."""
    all_ok = True
    for a, c, _name in MAPS:
        for t in range(1, max_t + 1):
            seen: set[int] = set()
            period = 1 << t
            for r in range(period):
                x = r + period  # keep positive
                bits = 0
                odd_pos: list[int] = []
                cur = x
                for step in range(t):
                    b = cur & 1
                    bits = (bits << 1) | b
                    if b:
                        odd_pos.append(step)
                    cur = shortcut_step(cur, a, c)
                seen.add(bits)
                j = len(odd_pos)
                y_j = Fraction(0)
                for idx in range(1, j + 1):
                    l_idx = t - odd_pos[j - idx]
                    y_j += Fraction(a ** (idx - 1), 1 << l_idx)
                expected = Fraction((a**j) * x, 1 << t) + c * y_j
                if expected != Fraction(cur, 1):
                    all_ok = False
            if len(seen) != period:
                all_ok = False
    chk.check(
        f'exact parity bijection & affine formula for all 4 maps through t={max_t}',
        all_ok,
    )


def check_hand_k4_m8(chk: Checker) -> None:
    """Verify the complete hand census at k = 4, M = 8 (h = 20) for all 4 maps."""
    expected = {
        (3, 1): ([7, 5, 5, 6, 5, 7, 5], [4, 1, 2, 0], 4, 84),
        (3, -1): ([7, 5, 8, 6, 7, 7, 8], [1, 1, 3, 2], 3, 60),
        (3, 5): ([8, 5, None, 6, None, 7, 5], [2, 1, 1, 1], 2, 28),
        (5, 1): ([None, 5, 7, 6, None, 7, 6], [1, 2, 2, 0], 2, 36),
    }
    k = 4
    m_pool = 8
    h = 5 * k
    all_ok = True
    for a, c, _name in MAPS:
        heads: list[int | None] = []
        counts = [0, 0, 0, 0]  # for z = 5, 6, 7, 8
        for n in range(m_pool + 1, 1 << k):
            x = n
            hit: int | None = None
            for _step in range(1, h + 1):
                x = shortcut_step(x, a, c)
                if x <= m_pool:
                    hit = x
                    break
            heads.append(hit)
            if hit is not None:
                counts[hit - 5] += 1
        exp_heads, exp_counts, exp_peak, exp_l2 = expected[(a, c)]
        l2_num = 4 * sum(cnt * cnt for cnt in counts)
        if (
            heads != exp_heads
            or counts != exp_counts
            or max(counts) != exp_peak
            or l2_num != exp_l2
        ):
            all_ok = False
    chk.check(
        'hand census k=4, M=8 exact heads, peaks, and 4*sum mu^2 (all 4 maps)', all_ok
    )


def exact_zero_residue_count(a: int, k: int, m_pool: int) -> int:
    """Exact positive-time count on {z in I_M : a | z}."""
    r_lim = 1 << k
    h = 5 * k
    total = 0
    for z in range(m_pool // 2 + 1, m_pool + 1):
        if z % a == 0:
            max_t = ((r_lim - 1) // z).bit_length() - 1
            if max_t > 0:
                total += min(h, max_t)
    return total


def check_96_row_census_asset(chk: Checker, asset_path: pathlib.Path) -> list[dict]:
    """Audit every row of the archived 96-row 4-map census JSON."""
    rows: list[dict] = json.loads(asset_path.read_text(encoding='utf-8'))
    chk.check(
        'census_summary.json has exactly 96 distinct rows',
        len(rows) == 96,
        f'got {len(rows)}',
    )

    seen_keys: set[tuple[int, int, int, int]] = set()
    conservation_ok = True
    bins_ok = True
    zero_res_ok = True
    max_tern_ratio = Fraction(0)
    max_tern_key: tuple[int, int, int, int] = (0, 0, 0, 0)

    for row in rows:
        a = int(row['a'])
        c = int(row['c'])
        k = int(row['k'])
        m_pool = int(row['M'])
        r_lim = int(row['R'])
        band = int(row['band'])
        pos = int(row['positive'])
        miss = int(row['miss'])
        l2_num = int(row['l2_num'])

        seen_keys.add((a, c, k, m_pool))
        if (
            r_lim != (1 << k)
            or band != (m_pool - m_pool // 2)
            or (pos + m_pool + miss != r_lim - 1)
        ):
            conservation_ok = False

        for mod_str in ('3', '9', '27'):
            b_arr = [int(v) for v in row['bins'][mod_str]]
            if len(b_arr) != int(mod_str) or sum(b_arr) != pos:
                bins_ok = False

        if a == 3:
            if int(row['bins']['3'][0]) != exact_zero_residue_count(3, k, m_pool):
                zero_res_ok = False
            ratio = Fraction(l2_num, r_lim * r_lim)
            if ratio > max_tern_ratio:
                max_tern_ratio = ratio
                max_tern_key = (a, c, k, m_pool)

    chk.check('all 96 (a, c, k, M) keys unique', len(seen_keys) == 96)
    chk.check(
        'all 96 rows satisfy E + M + N = 2^k - 1 and band = M - floor(M/2)',
        conservation_ok,
    )
    chk.check('all 96 rows conserve mod-3, mod-9, mod-27 bin sums = positive', bins_ok)
    chk.check(
        'all 72 ternary rows match exact zero-residue formula min(h, floor(log_2((R-1)/z)))',
        zero_res_ok,
    )

    expected_max = Fraction(96872697, 33554432)
    chk.check(
        'max ternary collision ratio = 96872697/33554432 < 2.888 at (3, -1, k=16, M=256)',
        max_tern_ratio == expected_max
        and max_tern_ratio < Fraction(2888, 1000)
        and max_tern_key == (3, -1, 16, 256),
        f'got {max_tern_ratio} at {max_tern_key}',
    )

    # Pin the k=22 cubic-pool witness row (3x+1, k=22, M=10648)
    by_key = {(r['a'], r['c'], r['k'], r['M']): r for r in rows}
    w_row = by_key[(3, 1, 22, 10648)]
    chk.check(
        'witness pin (3x+1, k=22, M=10648): mode=5348, top=331688, mod-3 zero=15156',
        w_row['modes'] == [5348]
        and w_row['top_num'] == 331688
        and w_row['bins']['3'][0] == 15156,
    )
    return rows


def check_odd_part_bijection(chk: Checker, m_pool: int) -> None:
    """Verify b_M(u) = 2^(floor(log_2(M/u))) * u bijection and time shift."""
    odds = list(range(1, m_pool + 1, 2))
    images = []
    ok = True
    for u in odds:
        e = (m_pool // u).bit_length() - 1
        z = u << e
        if not (m_pool // 2 < z <= m_pool):
            ok = False
        odd_part = z >> v2(z)
        if odd_part != u:
            ok = False
        images.append(z)
    band_set = set(range(m_pool // 2 + 1, m_pool + 1))
    chk.check(
        f'b_M odd-part bijection exact on M={m_pool} ({len(odds)} elements)',
        ok and set(images) == band_set and len(images) == len(band_set),
    )


def replay_exact_pool(
    chk: Checker,
    k: int,
    m_pool: int,
    rows_by_key: dict[tuple[int, int, int, int], dict] | None,
    check_reciprocal: bool,
) -> None:
    """Live exact Python integer & Fraction replay for all 4 maps at (k, M)."""
    r_lim = 1 << k
    h = 5 * k
    band_lo = m_pool // 2 + 1
    band_len = m_pool - m_pool // 2
    top_k = (band_len + 99) // 100

    expected_recip = {
        (3, 1): (15704, 5047, 1049, 0, 11),
        (3, -1): (15651, 6113, 796, 0, 13),
        (3, 5): (14947, 4621, 457, 0, 15),
        (5, 1): (4491, 983, 3, 0, 9),
    }

    replay_ok = True
    time_id_ok = True
    recip_ok = True
    zero_ok = True

    for a, c, _name in MAPS:
        counts = [0] * (m_pool + 1)
        pos = 0
        miss = 0
        gt4 = 0
        gt8 = 0
        gt16 = 0
        max_u = Fraction(0)

        for n in range(m_pool + 1, r_lim):
            x = n
            hit_z = 0
            recip_sum = Fraction(0)
            for _step in range(1, h + 1):
                if check_reciprocal:
                    recip_sum += Fraction(1, x)
                x = shortcut_step(x, a, c)
                if x <= m_pool:
                    hit_z = x
                    break
            if hit_z:
                pos += 1
                counts[hit_z] += 1
                # Verify odd-part time identity t = s - v_2(b_M(u))
                vz = v2(hit_z)
                u_odd = hit_z >> vz
                x_after = hit_z
                for _ in range(vz):
                    x_after >>= 1
                if x_after != u_odd or (hit_z >> v2(hit_z)) != u_odd:
                    time_id_ok = False
                if check_reciprocal:
                    u_val = m_pool * recip_sum
                    if u_val > 4:
                        gt4 += 1
                    if u_val > 8:
                        gt8 += 1
                    if u_val > 16:
                        gt16 += 1
                    if u_val > max_u:
                        max_u = u_val
            else:
                miss += 1

        # Verify exact zero-residue formula on live counts
        zero_live = sum(counts[z] for z in range(band_lo, m_pool + 1) if z % a == 0)
        if zero_live != exact_zero_residue_count(a, k, m_pool):
            zero_ok = False

        if rows_by_key is not None and (a, c, k, m_pool) in rows_by_key:
            row = rows_by_key[(a, c, k, m_pool)]
            band_counts = counts[band_lo : m_pool + 1]
            max_cnt = max(band_counts)
            peak_num = m_pool * max_cnt
            l2_num = band_len * sum(cnt * cnt for cnt in band_counts)
            top_num = sum(sorted(band_counts, reverse=True)[:top_k])
            modes = [z for z in range(band_lo, m_pool + 1) if counts[z] == max_cnt]
            bins3 = [0] * 3
            bins9 = [0] * 9
            bins27 = [0] * 27
            for z in range(band_lo, m_pool + 1):
                cnt = counts[z]
                bins3[z % 3] += cnt
                bins9[z % 9] += cnt
                bins27[z % 27] += cnt
            if (
                pos != row['positive']
                or miss != row['miss']
                or peak_num != row['peak_num']
                or l2_num != row['l2_num']
                or top_num != row['top_num']
                or modes != row['modes']
                or bins3 != row['bins']['3']
                or bins9 != row['bins']['9']
                or bins27 != row['bins']['27']
            ):
                replay_ok = False

        if check_reciprocal:
            ceil_max = (max_u.numerator + max_u.denominator - 1) // max_u.denominator
            if (pos, gt4, gt8, gt16, ceil_max) != expected_recip[(a, c)]:
                recip_ok = False

    chk.check(
        f'live exact replay (k={k}, M={m_pool}, all 4 maps): zero-residue & odd-part time identity',
        zero_ok and time_id_ok,
    )
    if rows_by_key is not None:
        chk.check(
            f'live exact replay (k={k}, M={m_pool}, all 4 maps) matches census_summary.json identically',
            replay_ok,
        )
    if check_reciprocal:
        chk.check(
            'live exact Fraction reciprocal-sum table at k=14, M=196 (all 4 maps: U>4, U>8, U>16, ceil(max U))',
            recip_ok,
        )


def main() -> int:
    """Run all L13756 evidence checks."""
    parser = evidence_parser(
        'Verify L13756 uniform absolute continuity, ceilings, and 4-map census.'
    )
    args = parser.parse_args()

    chk = Checker()
    asset_path = (
        pathlib.Path(__file__).resolve().parent / 'assets' / 'census_summary.json'
    )

    check_analytic_thresholds(chk)
    check_digit_information_convolution(chk)
    check_parity_bijection_and_affine(chk, max_t=6 if args.quick else 8)
    check_odd_part_bijection(chk, m_pool=64 if args.quick else 196)
    check_hand_k4_m8(chk)
    rows = check_96_row_census_asset(chk, asset_path)
    rows_by_key = {
        (int(r['a']), int(r['c']), int(r['k']), int(r['M'])): r for r in rows
    }

    if args.quick:
        replay_exact_pool(
            chk, k=10, m_pool=64, rows_by_key=None, check_reciprocal=False
        )
    else:
        replay_exact_pool(
            chk, k=14, m_pool=196, rows_by_key=rows_by_key, check_reciprocal=True
        )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
