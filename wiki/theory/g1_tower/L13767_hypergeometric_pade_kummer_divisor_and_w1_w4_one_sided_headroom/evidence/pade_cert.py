"""Finite Pade row, Kummer prime-cell divisor, and complete growth certificate replay for L13767.

Implements exact rational Kummer prime-cell savings with strict nonnegative-integer
triple validation, concave entropy tangent bounds in 256-bit flint.arb, complete
prime-free (mu = 1.55478) and Chebyshev Triple A (mu = 1.4409) box-forest replays,
and dict-keyed restricted-graph Lyapunov checks. Zero bare assert statements.
"""

from __future__ import annotations

import gzip
import json
from fractions import Fraction as F
from functools import lru_cache
from itertools import pairwise, product
from pathlib import Path

from flint import arb, ctx

ctx.prec = 256

UNIT = 2**40
LN2 = arb(2).log()
TH = arb(3).log() / LN2
THETA_HI_40 = F(1742684699132, UNIT)


def check(cond: bool, message: object) -> None:
    """Raise AssertionError when cond is false (active under python -O)."""
    if not cond:
        raise AssertionError(message)


@lru_cache(None)
def packet() -> dict:
    """Load and cache the compressed certificate packet JSON."""
    path = Path(__file__).with_name('certificates.json.gz')
    return json.loads(gzip.decompress(path.read_bytes()))


@lru_cache(None)
def ball(x: F) -> arb:
    """Convert an exact Fraction to a 256-bit flint.arb ball."""
    return arb(x.numerator) / x.denominator


def entropy(x: F, y: F) -> arb:
    """Compute the binary binomial entropy term (x+y)ln(x+y) - x ln x - y ln y."""

    def term(t: F) -> arb:
        z = ball(t)
        return z * z.log()

    return term(x + y) - term(x) - term(y)


def rate(a: F, b: F, place: int, num: bool, n0: int, saving: F) -> arb:
    """Certified base-2 upper rate bound (including all polynomial and adjacent-switch overheads)."""
    top = a if num else b
    rad = 9 if place == 3 and not num else 8

    def args(x: F) -> tuple[tuple[F, F], tuple[F, F]]:
        if num:
            return ((a - x, b if place == 2 else 1 - a), (x, 1 + b - x))
        return ((b - x, a), (x, 1 - a))

    def slope_ratio(x: F) -> F:
        (j, k), (v, w) = args(x)
        return rad * j * (w if num else v + w) / ((j + k) * v)

    left, right = F(0), top
    for _ in range(96):
        mid = (left + right) / 2
        if slope_ratio(mid) > 1:
            left = mid
        else:
            right = mid
    mid = (left + right) / 2
    slope = ball(slope_ratio(mid)).log()
    tangent = (
        sum((entropy(*pair) for pair in args(mid)), arb(0)) + ball(mid) * arb(rad).log()
    )
    tangent += abs(slope) * ball(top)
    factor = ((54 if place == 2 else 72) if num else 2) * (1 + b)
    overhead = ball(factor * n0 * (top * n0 + 1)).log() / n0
    return (tangent + overhead - ball(saving)) / LN2


def _validate_triple(ijk: object) -> tuple[int, int, int]:
    check(
        isinstance(ijk, (list, tuple)) and len(ijk) == 3,
        ('Kummer cell triple must have length 3', ijk),
    )
    i, j, k = ijk  # type: ignore[misc]
    for c in (i, j, k):
        check(
            isinstance(c, int) and not isinstance(c, bool) and c >= 0,
            ('Kummer cell coordinates must be nonnegative integers', ijk),
        )
    return i, j, k


def cell(a: F, b: F, n0: int, ijk: object) -> tuple[F, F]:
    """Compute the exact rational defect-2 Kummer prime-cell interval [lo, hi]."""
    i, j, k = _validate_triple(ijk)
    return (
        max((a + F(1, n0)) / (1 + i), b / (1 + j), (1 - a) / (1 + k)),
        (1 + b - F(1, n0)) / (i + j + k + 2),
    )


def saving_for(
    a: F,
    b: F,
    n0: int,
    triples: object,
    version: str,
    *,
    allow_e20: bool = True,
    allow_rs75: bool = True,
) -> F:
    """Compute certified Kummer prime-cell saving in nats per N under the requested Chebyshev set."""
    check(version in ('A', 'B', 'pair'), ('unknown Chebyshev version', version))
    upper = 1 + F(193378, 10**13)
    acc, end = F(0), F(0)
    intervals = [cell(a, b, n0, v) for v in triples]  # type: ignore[attr-defined]
    for lo, hi in sorted(intervals):
        check(end <= lo < hi and lo * n0 >= 5, 'Kummer cells overlap or cross 5')
        if version == 'A' and allow_e20 and bool(ball(hi * n0) > arb(20).exp()):
            lower = 1 - F(91639, 10**9)
        elif hi * n0 >= 1155901:
            lower = F(998697, 10**6)
        else:
            check(
                version == 'B' and allow_rs75 and hi * n0 >= 487381,
                'missing lower Chebyshev theta input',
            )
            lower = F(499, 500)
        acc += max(F(0), lower * hi - upper * lo)
        end = hi
    return acc


def extra_row(
    place: int,
    a: str | F,
    b: str | F,
    n0: int,
    primes: bool,
    *,
    allow_rs75: bool = True,
) -> tuple[arb, arb, arb, int, F]:
    """Build and certify an extra Place-2 or Place-3 Pade row (prime-free or Chebyshev B/pair)."""
    af, bf = F(a), F(b)
    cells: set[tuple[int, int, int]] = set()
    min_cut = 487381 if allow_rs75 else 1155901
    if primes:
        events = {
            F(j) / v
            for v in (af, bf, 1 - af, 1 + bf)
            for j in range(1, int(75 * v) + 1)
        }
        s_events = sorted(events)
        for x, y in pairwise(s_events):
            t = (x + y) / 2
            key = (int(af * t), int(bf * t), int((1 - af) * t))
            if sum(key) + 2 <= int((1 + bf) * t):
                lo, hi = cell(af, bf, n0, key)
                if lo < hi and lo * n0 >= 5 and hi * n0 >= min_cut:
                    cells.add(key)
    version = 'B' if allow_rs75 else 'pair'
    saving = (
        saving_for(af, bf, n0, cells, version, allow_rs75=allow_rs75)
        if primes
        else F(0)
    )
    d_rate = (arb(3) if place == 2 else 2 * TH) * ball(af + bf - F(1, n0))
    return (
        d_rate,
        rate(af, bf, place, True, n0, saving),
        rate(af, bf, place, False, n0, saving),
        len(cells),
        saving,
    )


@lru_cache(None)
def data_rows() -> dict[tuple[int, int], tuple[F, F, F, F, F]]:
    """Verify and return all 182 Chebyshev Triple A rows at N_0 = 625,000,000."""
    raw = packet()['rows']
    rows: dict[tuple[int, int], tuple[F, F, F, F, F]] = {}
    total_cells = 0
    e20_cells = 0
    sch_cells = 0
    e20_exp = arb(20).exp()
    n0 = 625000000
    for pidx, rr in enumerate(raw['full_rows']):
        place = 2 + pidx
        for i, (a_s, b_s, d_i, p_i, q_i, cells) in enumerate(rr):
            a_f, b_f = F(a_s), F(b_s)
            check([d_i, p_i, q_i] == raw['tables'][pidx][i], 'row digits')
            d_f, p_f, q_f = (F(w, UNIT) for w in (d_i, p_i, q_i))
            saving = saving_for(a_f, b_f, n0, cells, 'A')
            for triple in cells:
                total_cells += 1
                _lo, hi = cell(a_f, b_f, n0, triple)
                if bool(ball(hi * n0) > e20_exp):
                    e20_cells += 1
                else:
                    sch_cells += 1
            check(
                0 < a_f < 1
                and (1 - a_f) * n0 > 2
                and b_f > 0
                and min(d_f, p_f, q_f) > 0,
                'rate domain',
            )
            check(
                bool(
                    ball(d_f)
                    <= (arb(3) if place == 2 else 2 * TH) * ball(a_f + b_f - F(1, n0))
                ),
                'contact',
            )
            check(
                bool(rate(a_f, b_f, place, True, n0, saving) < ball(p_f)),
                'numerator rate',
            )
            check(
                bool(rate(a_f, b_f, place, False, n0, saving) < ball(q_f)),
                'denominator rate',
            )
            rows[place, i] = (d_f, p_f, q_f, a_f, b_f)
    check(
        len(rows) == 182
        and total_cells == 5122
        and e20_cells == 96
        and sch_cells == 5026,
        'row/cell counts',
    )
    return rows


def count_triple_a_rows_needing_e20() -> int:
    """Ablation: count how many of the 182 Triple A rows fail if BKLNW e^20 is downgraded to Sch 76."""
    raw = packet()['rows']
    n0 = 625000000
    failed = 0
    for pidx, rr in enumerate(raw['full_rows']):
        place = 2 + pidx
        for a_s, b_s, _d_i, p_i, q_i, cells in rr:
            a_f, b_f = F(a_s), F(b_s)
            p_f, q_f = F(p_i, UNIT), F(q_i, UNIT)
            sav_no_e20 = saving_for(a_f, b_f, n0, cells, 'A', allow_e20=False)
            p_ok = bool(rate(a_f, b_f, place, True, n0, sav_no_e20) < ball(p_f))
            q_ok = bool(rate(a_f, b_f, place, False, n0, sav_no_e20) < ball(q_f))
            if not (p_ok and q_ok):
                failed += 1
    return failed


@lru_cache(100000)
def coordinates(x: tuple[F, F, F, F, F, F]) -> tuple[arb, arb, arb, arb, arb, arb]:
    """Map normalized box corner parameters to certified 256-bit orbit coordinates."""
    a, b, r, lam, t, e = (ball(v) for v in x)
    u = 1 - a - t
    peak = 1 + (TH - 1) * u
    y = r * peak
    diff = (1 - r + e) * peak
    v = lam * diff / (2 - TH)
    s = diff + TH * v
    return a, b * y, s, u + v, (1 - b) * y - t + s, t


def verify_prime_free_growth() -> dict[str, int]:
    """Independently certify the complete zero-import prime-free mu = 1.55478 (H >= 20,000) certificate."""
    pf = packet()['prime_free']
    check(bool(ball(THETA_HI_40) > TH), 'theta upper endpoint')

    # 1. Verify all 7 prime-free rows at N_0 = 250 with saving = 0.
    n0 = 250
    row_table: dict[tuple[int, int], tuple[arb, arb, arb]] = {}
    pl_counts = {0: 0, 1: 0}
    for is_three, a_s, b_s, d_i, p_i, q_i in pf['rows']:
        place = 3 if is_three else 2
        a_f, b_f = F(a_s), F(b_s)
        d_f, p_f, q_f = F(d_i, UNIT), F(p_i, UNIT), F(q_i, UNIT)
        check((1 - a_f) * n0 >= 2, 'prime-free degree guard')
        d_lim = (2 * TH if is_three else arb(3)) * ball(a_f + b_f - F(1, n0))
        check(bool(ball(d_f) <= d_lim), 'prime-free row contact')
        check(
            bool(rate(a_f, b_f, place, True, n0, F(0)) <= ball(p_f)), 'prime-free row P'
        )
        check(
            bool(rate(a_f, b_f, place, False, n0, F(0)) <= ball(q_f)),
            'prime-free row Q',
        )
        row_table[is_three, pl_counts[is_three]] = (ball(d_f), ball(p_f), ball(q_f))
        pl_counts[is_three] += 1
    check(pl_counts == {0: 1, 1: 6}, 'prime-free row counts')

    # 2. Validate 29-state partition, matrix W29, and Lyapunov vector V29.
    part = pf['part']
    w_flat = pf['W']
    v_vec = pf['V']
    check(
        len(part) == 30
        and part[0] == 0
        and part[-1] == 100
        and all(x < y for x, y in pairwise(part)),
        'pf part',
    )
    check(len(w_flat) == 841 and len(v_vec) == 29 and min(v_vec) > 0, 'pf matrix sizes')
    for i in range(29):
        for j in range(29):
            check(
                50000 * w_flat[i * 29 + j] * v_vec[j] < 77739 * UNIT * v_vec[i],
                ('pf edge', i, j),
            )
            check(20 * v_vec[i] <= 21 * v_vec[j], ('pf oscillation', i, j))

    # 3. Traverse all 841 roots, checking low-ratio r <= 7/10 directly and high-ratio DAG + all 498 witness leaves.
    bins = [(F(a, 100), F(b, 100)) for a, b in pairwise(part)]
    nodes = pf['nodes']
    roots = pf['roots']
    witnesses = pf['witnesses']
    check(len(roots) == 841 and len(witnesses) == 498, 'pf forest counts')

    def root_box(root_idx: int) -> tuple[tuple[F, F], ...]:
        i, j = divmod(root_idx, 29)
        return (
            bins[i],
            bins[j],
            (F(7, 10), F(1)),
            (F(0), F(1)),
            (F(0), F(1, 20000)),
            (F(0), F(1, UNIT)),
        )

    def ref_box(w_entry: list) -> tuple[tuple[F, F], ...]:
        r_idx, steps, _side, _r_num = w_entry
        box = list(root_box(r_idx))
        for step in steps:
            coord, half_hi = divmod(step, 2)
            lo, hi = box[coord]
            mid = (lo + hi) / 2
            box[coord] = (mid, hi) if half_hi else (lo, mid)
        return tuple(box)

    checked_w: set[int] = set()
    retained = 0

    def visit(node_idx: int, box: tuple[tuple[F, F], ...], bound: F, fuel: int) -> None:
        nonlocal retained
        check(fuel > 0, 'pf forest fuel')
        code, left, right = nodes[node_idx]
        if code == 0:
            check(
                box[2][1]
                * (1 + (THETA_HI_40 - 1) * max(F(0), 1 - box[0][0] - box[4][0]))
                <= bound,
                'pf retained',
            )
            retained += 1
        elif 10 <= code < 16:
            j = code - 10
            lo, hi = box[j]
            mid = (lo + hi) / 2
            first_ends, second_ends = (
                ((lo, mid), (mid, hi)) if j < 2 else ((mid, hi), (lo, mid))
            )
            visit(left, (*box[:j], first_ends, *box[j + 1 :]), bound, fuel - 1)
            visit(right, (*box[:j], second_ends, *box[j + 1 :]), bound, fuel - 1)
        else:
            wi, side = divmod(code - 20, 6)
            check(0 <= wi < len(witnesses) and side in (0, 1), 'pf leaf tag')
            w_entry = witnesses[wi]
            check(side == w_entry[2], 'pf witness side')
            w_box = ref_box(w_entry)
            check(box == w_box, 'pf witness box exact match')
            if wi in checked_w:
                return
            d_b, p_b, q_b = row_table[side, w_entry[3]]
            for corner in product(*w_box):
                a_c, b_c, s_c, m_c, l_c, t_c = coordinates(corner)
                n_c, mod_c, act_c = (
                    (l_c / 3, TH * m_c, b_c) if side else (m_c / 2, l_c, a_c)
                )
                check(bool(n_c > (n0 + 1) * t_c), ('pf row scale', wi))
                rhs = (act_c + p_b * n_c).max(s_c + q_b * n_c)
                check(
                    bool(mod_c > rhs) and bool(d_b * (n_c - t_c) > rhs),
                    ('pf witness', wi),
                )
            checked_w.add(wi)

    for r_idx in range(841):
        i, j = divmod(r_idx, 29)
        bound = F(w_flat[r_idx], UNIT)
        check(
            F(7, 10) * (1 + (THETA_HI_40 - 1) * (1 - bins[i][0])) <= bound,
            ('pf low coverage', i, j),
        )
        visit(roots[r_idx], root_box(r_idx), bound, 15)

    active_count = len(checked_w)
    check(active_count == 477, ('unexpected active pf witness count', active_count))
    # Also certify the remaining memo-table entries so all 498 are verified.
    for wi, w_entry in enumerate(witnesses):
        if wi in checked_w:
            continue
        w_box = ref_box(w_entry)
        side = w_entry[2]
        d_b, p_b, q_b = row_table[side, w_entry[3]]
        for corner in product(*w_box):
            a_c, b_c, s_c, m_c, l_c, t_c = coordinates(corner)
            n_c, mod_c, act_c = (
                (l_c / 3, TH * m_c, b_c) if side else (m_c / 2, l_c, a_c)
            )
            check(bool(n_c > (n0 + 1) * t_c), ('pf memo row scale', wi))
            rhs = (act_c + p_b * n_c).max(s_c + q_b * n_c)
            check(
                bool(mod_c > rhs) and bool(d_b * (n_c - t_c) > rhs),
                ('pf memo witness', wi),
            )
        checked_w.add(wi)
    check(len(checked_w) == 498, ('all 498 pf witnesses verified', len(checked_w)))
    return {
        'rows': 7,
        'roots': 841,
        'witnesses': active_count,
        'memo_witnesses': len(checked_w),
        'retained': retained,
        'edges': 841,
    }


def verify_strong_certificate() -> dict[str, object]:
    """Independently certify the complete Chebyshev Triple A mu = 1.4409 (H >= 5e10) and restricted-graph certificates."""
    rows = data_rows()
    forest = packet()['forest']
    witnesses = packet()['witnesses']
    check(bool(ball(THETA_HI_40) > TH), 'theta endpoint')

    def to_box(raw_box: list) -> tuple[tuple[F, F], ...]:
        return tuple((F(lo[0], lo[1]), F(hi[0], hi[1])) for lo, hi in raw_box)

    checked: set[int] = set()
    retained = 0

    def visit(node: int, box: tuple[tuple[F, F], ...], bound: F) -> None:
        nonlocal retained
        code, left, right = forest['nodes'][node]
        if code == 0:
            check(
                box[2][1]
                * (1 + (THETA_HI_40 - 1) * max(F(0), 1 - box[0][0] - box[4][0]))
                <= bound,
                'retained',
            )
            retained += 1
        elif 10 <= code < 16:
            j = code - 10
            a_v, b_v = box[j]
            half = (a_v + b_v) / 2
            for nxt, ends in ((left, (a_v, half)), (right, (half, b_v))):
                check(nxt < node, 'cyclic forest')
                visit(nxt, (*box[:j], ends, *box[j + 1 :]), bound)
        else:
            wi, side = divmod(code - 20, 6)
            check(wi >= 0 and side in (0, 1), 'leaf tag')
            witness = witnesses[wi]
            w_box = to_box(witness['box'])
            check(
                side == int(witness['place'])
                and all(c <= a <= b <= d for (a, b), (c, d) in zip(box, w_box)),
                'witness containment',
            )
            if wi in checked:
                return
            place = side + 2
            d_f, p_f, q_f, _, _ = rows[place, witness['index']]
            d_b, p_b, q_b = ball(d_f), ball(p_f), ball(q_f)
            for corner in product(*w_box):
                a_c, b_c, s_c, m_c, l_c, t_c = coordinates(corner)
                n_c, mod_c, act_c = (
                    (l_c / 3, TH * m_c, b_c) if side else (m_c / 2, l_c, a_c)
                )
                check(bool(n_c > (625000000 + 1) * t_c), 'row scale')
                rhs = (act_c + p_b * n_c).max(s_c + q_b * n_c)
                check(
                    bool(mod_c > rhs) and bool(d_b * (n_c - t_c) > rhs),
                    ('witness', wi, corner),
                )
            checked.add(wi)

    roots = []
    for item in forest['roots']:
        box = to_box(item['box'])
        check(
            box[2:]
            == (
                (F(7, 10), F(1)),
                (F(0), F(1)),
                (F(0), F(1, 50000000000)),
                (F(0), F(1, UNIT)),
            ),
            'outer box',
        )
        bound = F(item['bound'], UNIT)
        visit(item['node'], box, bound)
        roots.append((box[0], box[1], bound))

    part, w_mat, v_vec = (packet()[k] for k in ('part', 'W', 'V'))
    check(
        len(w_mat) == 961
        and len(v_vec) == 31
        and min(v_vec) > 0
        and 10 * max(v_vec) <= 11 * min(v_vec),
        'weights',
    )
    check(
        len(part) == 32
        and part[0] == 0
        and part[-1] == 100
        and all(x < y for x, y in pairwise(part)),
        'partition',
    )
    bins = [(F(a, 100), F(b, 100)) for a, b in pairwise(part)]
    for i, (a_lo, a_hi) in enumerate(bins):
        for j, (c_lo, c_hi) in enumerate(bins):
            w_ij = F(w_mat[i * 31 + j], UNIT)
            check(
                any(
                    lo_a <= a_lo <= a_hi <= u and v <= c_lo <= c_hi <= z and s <= w_ij
                    for (lo_a, u), (v, z), s in roots
                ),
                'high coverage',
            )
            check(
                F(7, 10) * (1 + (THETA_HI_40 - 1) * (1 - a_lo)) <= w_ij, 'low coverage'
            )
            check(10000 * w_ij * v_vec[j] < 14409 * v_vec[i], 'weighted inequality')
    check(
        len(roots) == 848 and len(checked) == 5053 and retained == 4310, 'forest counts'
    )

    # Restricted cofactor-cap graphs using dict-keyed weights (valid for arbitrary bin subsets).
    prefactors: dict[F, F] = {}
    for a_cap, goal in [
        (F(1, 50), F(1372, 1000)),
        (F(1, 10), F(1385, 1000)),
        (F(1, 4), F(143, 100)),
    ]:
        subset = [i for i, (a_lo, _a_hi) in enumerate(bins) if a_lo < a_cap]
        weights: dict[int, F] = {i: F(1) for i in subset}
        for _ in subset:
            weights = {
                i: max(
                    [weights[i]]
                    + [F(w_mat[i * 31 + j], UNIT) * weights[j] / goal for j in subset]
                )
                for i in subset
            }
        check(
            all(
                F(w_mat[i * 31 + j], UNIT) * weights[j] <= goal * weights[i]
                for i in subset
                for j in subset
            ),
            ('restricted growth', a_cap, goal),
        )
        prefactors[a_cap] = max(weights.values()) / min(weights.values())

    return {
        'rows': 182,
        'roots': len(roots),
        'witnesses': len(checked),
        'retained': retained,
        'edges': 961,
        'prefactors': prefactors,
    }
