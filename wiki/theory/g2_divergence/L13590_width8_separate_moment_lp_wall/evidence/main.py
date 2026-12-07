"""Evidence for L13590: width-8 certificates and universal separate-moment L^p wall."""

from __future__ import annotations

import math
import sys
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def _dec_log2(x: Decimal) -> Decimal:
    return x.ln() / Decimal(2).ln()


def _dec_h2(x: Decimal) -> Decimal:
    return -x * _dec_log2(x) - (Decimal(1) - x) * _dec_log2(Decimal(1) - x)


def _floor_log2(val: Fraction) -> int:
    num, den = val.numerator, val.denominator
    f = num.bit_length() - den.bit_length()
    if f >= 0:
        return f if num >= (den << f) else f - 1
    return f if (num << (-f)) >= den else f - 1


def _phase_cuts(m: int) -> list[Fraction]:
    cuts: set[Fraction] = set()
    for i in range(m + 1):
        v = Fraction(1, 3**i)
        cuts.add(v / (Fraction(2) ** _floor_log2(v)))
    return sorted(cuts)


def _advances_of(u: Fraction, m: int) -> tuple[int, ...]:
    fl = [_floor_log2(u * (3**i)) for i in range(m + 1)]
    return tuple(fl[i + 1] - fl[i] for i in range(m))


def _all_cells(m: int) -> list[tuple[Fraction, tuple[int, ...]]]:
    cuts = _phase_cuts(m)
    res: list[tuple[Fraction, tuple[int, ...]]] = []
    for idx, u in enumerate(cuts):
        nxt = cuts[idx + 1] if idx + 1 < len(cuts) else Fraction(2)
        adv = _advances_of(u, m)
        if adv != _advances_of((u + nxt) / 2, m):
            msg = f'Non-constant phase cell {idx} at length {m}'
            raise RuntimeError(msg)
        res.append((u, adv))
    return res


def _count_words_and_bridges(adv: tuple[int, ...]) -> tuple[int, int, int]:
    dp_all = [1, 1, 1]
    dp_b1 = [0, 1, 0]
    words_m = 0
    for idx, a in enumerate(adv):
        if idx == len(adv) - 1:
            words_m = sum(dp_all)
        nxt_all = [0, 0, 0]
        nxt_b1 = [0, 0, 0]
        for b in range(3):
            for bn in range(3):
                if bn < b + a:
                    nxt_all[bn] += dp_all[b]
                    nxt_b1[bn] += dp_b1[b]
        dp_all = nxt_all
        dp_b1 = nxt_b1
    return words_m, sum(dp_all), dp_b1[1]


def check_cert1_length_120(chk: Checker) -> None:
    """Certify max L13504 words, max 121-site strings, and min bridges over 121 length-120 cells."""
    cells = _all_cells(120)
    max_words = (-1, -1)
    max_strings = (-1, -1)
    min_bridges = (10**100, -1)
    for idx, (_u, adv) in enumerate(cells):
        wm, sm1, br = _count_words_and_bridges(adv)
        if wm > max_words[0]:
            max_words = (wm, idx)
        if sm1 > max_strings[0]:
            max_strings = (sm1, idx)
        if br < min_bridges[0]:
            min_bridges = (br, idx)

    chk.check(
        'Cert 1a: 121 length-120 cells max L13504 words < 2^136 & max 121-site strings > 2^136',
        len(cells) == 121
        and max_words == (61220948552381401735666091593080771546435, 48)
        and max_words[0] < (1 << 136)
        and max_strings == (150419736365798555372543499204484753628919, 98)
        and max_strings[0] > (1 << 136),
        f'words_max cell={max_words[1]}, strings_max cell={max_strings[1]}',
    )
    chk.check(
        'Cert 1b: 121 length-120 cells min tied bridges > 2^133',
        min_bridges == (12527248470280220602622019860835545288547, 47)
        and min_bridges[0] > (1 << 133),
        f'bridges_min cell={min_bridges[1]}',
    )


def check_cert2_e6_mod_729(chk: Checker) -> None:
    """Certify E_6 mod 729 at phase 0 (117 legal strings, 85 residues, max circular gap 36)."""
    adv = _advances_of(Fraction(1), 6)
    a_sums = [0]
    for a in adv:
        a_sums.append(a_sums[-1] + a)
    residues: set[int] = set()
    legal = 0
    for bs in product(range(3), repeat=6):
        seq = (*bs, 1)
        if all(adv[i] + seq[i] - seq[i + 1] >= 1 for i in range(6)):
            legal += 1
            s = (
                sum((3 ** (5 - i)) * (1 << (a_sums[i] + 2 - bs[i])) for i in range(6))
                % 729
            )
            residues.add(s)
    sorted_r = sorted(residues)
    gaps = [sorted_r[i + 1] - sorted_r[i] for i in range(len(sorted_r) - 1)]
    gaps.append(729 - sorted_r[-1] + sorted_r[0])
    chk.check(
        'Cert 2: E_6 mod 729 at phase 0 (117 strings, 85 residues, max gap 36)',
        adv == (1, 2, 1, 2, 1, 2)
        and legal == 117
        and len(sorted_r) == 85
        and max(gaps) == 36,
    )


def _compute_e3_carry_dp(adv: tuple[int, ...]) -> tuple[int, int]:
    m = len(adv)
    tolls = (4, 2, 1)
    pairs = [(x, y) for x in range(3) for y in range(x, 3)]
    pair_toll = [tolls[x] + tolls[y] for x, y in pairs]
    pair_mult = [1 if x == y else 2 for x, y in pairs]

    back_pair: dict[int, list[list[tuple[int, int]]]] = {}
    for a in (1, 2):
        bp: list[list[tuple[int, int]]] = [[] for _ in range(len(pairs))]
        for j, (v, w) in enumerate(pairs):
            for idx, (x, y) in enumerate(pairs):
                ways = 0
                if v < x + a and w < y + a:
                    ways += 1
                if x != y and v < y + a and w < x + a:
                    ways += 1
                if ways:
                    bp[j].append((idx, ways))
        back_pair[a] = bp

    dp: dict[tuple[int, int, int], int] = {}
    for p1 in range(6):
        for p2 in range(6):
            delta = pair_toll[p1] - pair_toll[p2]
            if delta % 3 == 0:
                h_val = -delta // 3
                dp[(p1, p2, h_val)] = (
                    dp.get((p1, p2, h_val), 0) + pair_mult[p1] * pair_mult[p2]
                )

    for i in range(m - 2, -1, -1):
        a = adv[i]
        bp = back_pair[a]
        mul = 1 << a
        ndp: dict[tuple[int, int, int], int] = {}
        for (p1_next, p2_next, h_next), cnt in dp.items():
            base = mul * h_next
            for p1, w1 in bp[p1_next]:
                t1 = pair_toll[p1]
                for p2, w2 in bp[p2_next]:
                    num = base - (t1 - pair_toll[p2])
                    if num % 3 == 0:
                        key = (p1, p2, num // 3)
                        ndp[key] = ndp.get(key, 0) + cnt * w1 * w2
        dp = ndp

    e3 = sum(dp.values())
    e0 = sum(cnt for (_p1, _p2, h_val), cnt in dp.items() if h_val == 0)
    return e0, e3


def _brute_e3(adv: tuple[int, ...]) -> tuple[int, int]:
    m = len(adv)
    tolls = (4, 2, 1)
    a_sums = [0]
    for a in adv[:-1]:
        a_sums.append(a_sums[-1] + a)
    words: list[int] = []
    for bs in product(range(3), repeat=m):
        if all(bs[i + 1] < bs[i] + adv[i] for i in range(m - 1)):
            chart = sum(
                (3 ** (m - 1 - i)) * (1 << a_sums[i]) * tolls[bs[i]] for i in range(m)
            )
            words.append(chart)
    c_sums = Counter(c1 + c2 for c1 in words for c2 in words)
    e0 = sum(v * v for v in c_sums.values())
    mod = 3**m
    c_mod = Counter((c1 + c2) % mod for c1 in words for c2 in words)
    e3 = sum(v * v for v in c_mod.values())
    return e0, e3


def check_cert3_e3_len24(chk: Checker) -> None:
    """Cross-check carry DP at length 5 and certify max E_3 over 25 length-24 cells."""
    brute_ok = all(
        _compute_e3_carry_dp(adv) == _brute_e3(adv) for _u, adv in _all_cells(5)
    )
    chk.check(
        'Cert 3 pre-check: carry DP matches brute force on all 6 length-5 cells',
        brute_ok,
    )

    cells24 = _all_cells(24)
    max_e3 = (-1, -1)
    for idx, (_u, adv) in enumerate(cells24):
        _e0, e3 = _compute_e3_carry_dp(adv)
        if e3 > max_e3[0]:
            max_e3 = (e3, idx)
    chk.check(
        'Cert 3: max E_3 over 25 length-24 cells equals 26847530972192675755981 < 2^75',
        len(cells24) == 25
        and max_e3 == (26847530972192675755981, 19)
        and max_e3[0] < (1 << 75),
        f'cell={max_e3[1]}',
    )


def check_cert4_and_wall_constants(chk: Checker) -> None:
    """Certify Cert 4 inequalities, 2^133 > 3^80, wall exponents, and Fejer weights."""
    int_cert4 = (1 << 361) * (100**300) < (3**300) * (7**21) * (93**279)
    int_wall = (1 << 133) > (3**80)
    chk.check(
        'Cert 4 exact integer inequality 2^361 * 100^300 < 3^300 * 7^21 * 93^279',
        int_cert4,
    )
    chk.check(
        'Wall exact integer witness 2^133 > 3^80',
        int_wall,
        f'ratio={(1 << 133) / (3**80):.4f}',
    )

    with localcontext() as ctx:
        ctx.prec = 100
        alpha = _dec_log2(Decimal(3))
        gamma1 = (
            Decimal(136) / Decimal(120)
            + _dec_h2(Decimal(7) / Decimal(100))
            + Decimal(7) / Decimal(100)
        ) / (Decimal(2) * alpha)
        g_const = (Decimal(2) * alpha - Decimal(3)) * _dec_log2(Decimal(6)) + (
            Decimal(2) - alpha
        ) * _dec_log2(Decimal(15))
        gamma2 = (Decimal(3) * g_const + Decimal(75) / Decimal(24)) / (
            Decimal(12) * alpha
        ) + (_dec_h2(Decimal(1) / Decimal(1000)) + Decimal(3) / Decimal(2000)) / alpha
        delta8 = Decimal(133) / (Decimal(120) * alpha)
        d130 = Decimal(130) / (Decimal(120) * alpha)
        wall = delta8 / (Decimal(2) - delta8)
        c_star = Decimal(2) / (Decimal(2) - delta8)
        p4_bound = (Decimal(4) * delta8 - Decimal(1)) / Decimal(3)

        chk.check(
            '100-digit Decimal enclosures for gamma_1, g, gamma_2, delta_8, 130/(120 alpha)',
            Decimal('0.49504546') < gamma1 < Decimal('0.49504547')
            and Decimal('2.06075585') < g_const < Decimal('2.06075586')
            and Decimal('0.49749655') < gamma2 < Decimal('0.49749656')
            and Decimal('0.69928047') < delta8 < Decimal('0.69928048')
            and Decimal('0.68350723') < d130 < Decimal('0.68350724'),
        )
        chk.check(
            'Universal L^p wall delta_8/(2 - delta_8), c*, and p=4 specialization',
            Decimal('0.53761050') < wall < Decimal('0.53761051')
            and Decimal('1.53761050') < c_star < Decimal('1.53761051')
            and Decimal('0.59904063') < p4_bound < Decimal('0.59904064')
            and wall > Decimal('0.5'),
            f'wall={str(wall)[:14]}, c*={str(c_star)[:14]}',
        )

    # Exact probability sum of Fejer weights w(xi) = (1 - |xi|/H_0) / H_0
    weights_ok = all(
        sum((Fraction(1) - Fraction(abs(xi), h0)) / h0 for xi in range(-h0 + 1, h0))
        == Fraction(1)
        for h0 in (1, 2, 3, 9, 27, 81)
    )
    chk.check('Fejer probability weights sum exactly to 1', weights_ok)


def check_cert5_small_cases(chk: Checker, quick: bool) -> None:
    """Recompute all small-case pass and relaxed-pass table rows in exact arithmetic."""
    rows: list[tuple[int, Fraction, int, int | None, int, int]] = [
        (6, Fraction(1), -217, 546, 11, 6),
        (6, Fraction(3, 2), 295, 772, 8, 6),
        (8, Fraction(1), -2465, 9983, 19, 6),
        (8, Fraction(3, 2), 1631, 6182, 10, 6),
        (9, Fraction(3, 2), -3299, 26220, 30, 15),
        (10, Fraction(1), -26281, 150099, 17, 8),
        (10, Fraction(3, 2), 6487, 33776, 21, 16),
        (12, Fraction(1), -7153, None, 89, 68),
        (12, Fraction(3, 2), -7153, None, 202, 101),
        (15, Fraction(1), -5960299, None, 164, 75),
    ]
    active_rows = [row for row in rows if row[0] <= 10] if quick else rows
    all_match = True

    for n, u_plus, k_exp, rel_exp, pd_exp, pw_exp in active_rows:
        p_mod = 3**n
        adv_m = _advances_of(Fraction(1), n)
        adv_p = _advances_of(u_plus, n)
        a_m = [0]
        for a in adv_m:
            a_m.append(a_m[-1] + a)
        a_p = [0]
        for a in adv_p:
            a_p.append(a_p[-1] + a)
        d_m = 1 << a_m[n]
        d_p = 1 << a_p[n]
        m_pow = d_p // math.gcd(d_m, d_p)
        k_val = m_pow * d_m - p_mod
        if k_val != k_exp:
            all_match = False
            break

        past_by_b: list[list[tuple[int, tuple[int, ...]]]] = [[], [], []]
        future_by_b: list[list[tuple[int, tuple[int, ...]]]] = [[], [], []]

        def gen_past(
            idx: int,
            b: int,
            chart: int,
            s_list: list[int],
            adv_cur: tuple[int, ...] = adv_m,
            a_cur: list[int] = a_m,
            n_cur: int = n,
            out_past: list[list[tuple[int, tuple[int, ...]]]] = past_by_b,
        ) -> None:
            if idx == n_cur:
                out_past[b].append((chart, tuple(s_list[:-1])))
                return
            a_val = adv_cur[idx]
            nchart = chart + ((3 ** (n_cur - 1 - idx)) << (a_cur[idx] + 2 - b))
            for bn in range(3):
                e_val = a_val + b - bn
                if e_val >= 1:
                    s_list.append(s_list[-1] + e_val)
                    gen_past(idx + 1, bn, nchart, s_list)
                    s_list.pop()

        for b0 in range(3):
            gen_past(0, b0, 0, [0])

        def gen_future(
            idx: int,
            b: int,
            chart: int,
            e_list: list[int],
            s_list: list[int],
            b0_fixed: int,
            adv_cur: tuple[int, ...] = adv_p,
            a_cur: list[int] = a_p,
            n_cur: int = n,
            out_fut: list[list[tuple[int, tuple[int, ...]]]] = future_by_b,
        ) -> None:
            if idx == n_cur:
                if e_list[0] < 2:
                    return
                run1 = 0
                for j in range(n_cur - 1, -1, -1):
                    run1 = run1 + 1 if e_list[j] == 1 else 0
                    if 3 * (1 + run1) > 3 + 2 * s_list[j]:
                        return
                out_fut[b0_fixed].append((chart, tuple(s_list[:-1])))
                return
            a_val = adv_cur[idx]
            nchart = chart + ((3 ** (n_cur - 1 - idx)) << (a_cur[idx] + 2 - b))
            for bn in range(3):
                e_val = a_val + b - bn
                if e_val >= 1:
                    if idx == 0 and e_val < 2:
                        continue
                    e_list.append(e_val)
                    s_list.append(s_list[-1] + e_val)
                    gen_future(idx + 1, bn, nchart, e_list, s_list, b0_fixed)
                    e_list.pop()
                    s_list.pop()

        for b0 in range(3):
            gen_future(0, b0, 0, [], [0], b0)

        inv_dm = pow(d_m, -1, p_mod)
        fut_by_b_res: list[dict[int, list[tuple[int, tuple[int, ...]]]]] = [{}, {}, {}]
        for b in range(3):
            fmap = fut_by_b_res[b]
            for cp, sp in future_by_b[b]:
                fmap.setdefault((-cp) % d_p, []).append((cp, sp))

        pass_diffs: set[int] = set()
        pass_ws: set[int] = set()
        for b in range(3):
            fmap = fut_by_b_res[b]
            for cm, sm in past_by_b[b]:
                w = (cm * inv_dm) % p_mod
                if w == 0:
                    w = p_mod
                v2w = (w & -w).bit_length() - 1
                if v2w != 2 - b or ((w >> (2 - b)) & 3) != 1:
                    continue
                cands = fmap.get((p_mod * w) % d_p)
                if not cands:
                    continue
                for cp, sp in cands:
                    max_same = max(Counter(sp[i] - sm[i] for i in range(n)).values())
                    if (n - max_same) * 10 > n:
                        pass_diffs.add(cp - m_pow * cm)
                        pass_ws.add(w)

        if len(pass_diffs) != pd_exp or len(pass_ws) != pw_exp:
            all_match = False
            break

        if rel_exp is not None:
            inv_p = pow(p_mod, -1, d_p)
            rel_diffs: set[int] = set()
            for b in range(3):
                mod_low = 1 << (4 - b)
                target_low = (k_val * (1 << (2 - b))) % mod_low
                for cm, sm in past_by_b[b]:
                    mcm = m_pow * cm
                    if k_val > 0:
                        lo_num, hi_num = k_val - mcm, k_val * p_mod - mcm
                    else:
                        lo_num, hi_num = k_val * p_mod - mcm, k_val - mcm
                    x_lo = (lo_num + p_mod - 1) // p_mod
                    x_hi = hi_num // p_mod
                    if x_lo > x_hi:
                        continue
                    for cp, sp in future_by_b[b]:
                        delta = cp - mcm
                        x0 = (delta * inv_p) % d_p
                        k_start = (x_lo - x0 + d_p - 1) // d_p
                        x_val = x0 + k_start * d_p
                        ok = False
                        while x_val <= x_hi:
                            if (p_mod * x_val + mcm) % mod_low == target_low:
                                ok = True
                                break
                            x_val += d_p
                        if not ok:
                            continue
                        max_same = max(
                            Counter(sp[i] - sm[i] for i in range(n)).values()
                        )
                        if (n - max_same) * 10 > n:
                            rel_diffs.add(delta)
            if len(rel_diffs) != rel_exp:
                all_match = False
                break

    chk.check(
        f'Cert 5: exact match on {len(active_rows)}/{len(rows)} small-cases table rows',
        all_match,
    )


def main() -> int:
    """Run all L13590 evidence checks and return exit status."""
    parser = evidence_parser((__doc__ or '').split('\n')[0])
    args = parser.parse_args()
    chk = Checker()

    check_cert1_length_120(chk)
    check_cert2_e6_mod_729(chk)
    check_cert3_e3_len24(chk)
    check_cert4_and_wall_constants(chk)
    check_cert5_small_cases(chk, quick=args.quick)
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
