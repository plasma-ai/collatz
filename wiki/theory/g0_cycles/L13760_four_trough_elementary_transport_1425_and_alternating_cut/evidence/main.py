#!/usr/bin/env python3
"""Exact integer, Fraction, and 2500-bit flint.arb verification suite for L13760.

Verifies:
  1. Scalar guards: 9906/6250 < log_2 3 < 317/200, all-distance height
     prefactor 45112655295431/23149125000000 < 1.94878448, DMAX = 10^6/1416187,
     saturated three-run stress point < 0.351 H_1, and 1/ln(57/40) > 2.82348.
  2. Exact rational reconstruction of all 64 trees in transport1425.json
     (3,920 nodes, 3,187 leaves) proving P_{i+4} <= Q_{a,b} max(P_i, 20000) <
     (57/40)^4 max(P_i, 20000), exact closed-walk spectral product D_* on
     1 -> 5 -> 6 -> 7 -> 1, per-circuit rate D_*^(1/16) in
     (1424623323407/10^12, 1424623323408/10^12), all eight exact rational
     fourth-power Lyapunov weights Y_0..Y_7 >= 1 satisfying Q_{a,b}^4 Y_b <=
     D_* Y_a, and restart floor 20000 max Z_a < 20018.77002.
  3. Scoped 62 -> 138 -> 62 alternating pair cut H_2/H_0 < (69979/50000)^2.
  4. Empirical non-cyclic orbit tree walks (starting down to x_0 = 1 and up to
     25,000 bits) and true-trough 4-tuple determinant sign/nonvanishing checks.
"""

from __future__ import annotations

import json
import pathlib
import sys
import time
from fractions import Fraction
from itertools import product

from flint import arb, ctx

from tools import Checker, evidence_parser

CERT_PATH = pathlib.Path(__file__).resolve().with_name('transport1425.json')
BLOCK = 4
FLOOR = 20000
RATE = Fraction(57, 40)
S0 = Fraction(9906, 6250)
S1 = Fraction(317, 200)
EXPECTED_GRID = (0, 25, 40, 50, 60, 70, 80, 90, 100)
EXPECTED_W = (
    1000000,
    1147328,
    1234043,
    1242072,
    1297683,
    1351582,
    1385948,
    1385714,
    1416187,
)
EXPECTED_D_STAR = Fraction(
    57574582645565077747524970940200479161623072449957,
    2 * 10**47,
)
EXPECTED_Y = (
    Fraction(
        95879722635315065338440444132428284572966119971286347744690946249686970519103162713350614051461526430860289748992,
        95687886639230991711846846691549442281059291880188268830856908788201862856657768055515222658614493132110156303875,
    ),
    Fraction(
        49003342822356249152631550091456825235738663584092556991027406392106163675362117,
        48912113596182573907995327765585367033090499373680382536485590223680698801250000,
    ),
    Fraction(1),
    Fraction(1),
    Fraction(
        82942171269258665156770372432750475564204550659057743504005645508633497031895787547718237286846338527606753260241,
        82870814170275085674419327001408489388011732642293491268672612201187178712614185174251235456732546225000000000000,
    ),
    Fraction(
        1960040541359326242908057890338146162481351811163159062542082965827533034947984,
        1954730614062406486821739079623421140769090546415404661377597331609343410524025,
    ),
    Fraction(
        2889551111388738151530571356656773384321968529092094561,
        2878729132278253887376248547010023958081153622497850000,
    ),
    Fraction(
        2889551111388738151530571356656773384321968529092094561,
        2882605770897335034053179569957145573660099883056640625,
    ),
)


def arb_pos_upper(val: arb) -> arb:
    """Return a certified upper bound on max(0, val) using explicit ball endpoints."""
    hi = val.upper()
    return hi if bool(hi > arb(0)) else arb(0)


def next_ordinary_head(x: int) -> tuple[int, int, int, int]:
    """From odd x >= 1, return (d, u, b, x_next) for one ordinary circuit."""
    y = x + 1
    d = (y & -y).bit_length() - 1
    u = y >> d
    peak = (3**d) * u - 1
    b = (peak & -peak).bit_length() - 1
    return d, u, b, peak >> b


def next_true_trough(x: int) -> tuple[int, int, int, int, int, int, int] | None:
    """From true trough x = 3 (mod 4), follow one complete true-trough run."""
    y = x + 1
    r = (y & -y).bit_length() - 1
    a = y >> r
    cur = 2 * (3 ** (r - 1)) * a - 1
    v = 0
    drop = 0
    while True:
        t = 3 * cur + 1
        e = (t & -t).bit_length() - 1
        if e < 2:
            return None
        cur = t >> e
        v += 1
        drop += e
        if cur % 4 == 3 or cur == 1:
            break
    if cur == 1:
        return None
    rn = ((cur + 1) & -(cur + 1)).bit_length() - 1
    an = (cur + 1) >> rn
    m_exp = r - 1 + v
    l_exp = drop + rn - 1
    c_val = (an << l_exp) - (3**m_exp) * a
    return cur, a, an, m_exp, l_exp, c_val, drop


def check_scalar_guards_and_alternating_cut(chk: Checker) -> None:
    """Verify Clause (a) stress point, Clause (b3) prefactors, and Clause (c) 62->138->62 cut."""
    ctx.prec = 2500
    l2 = arb(2).log()
    l3 = arb(3).log()
    theta = l3 / l2

    ok_scalars = True
    if not (
        bool((arb(S0.numerator) / S0.denominator).upper() < theta.lower())
        and bool(theta.upper() < (arb(S1.numerator) / S1.denominator).lower())
    ):
        ok_scalars = False

    weights = [Fraction(w, 10**6) for w in EXPECTED_W]
    grid = [Fraction(g, 100) for g in EXPECTED_GRID]
    pmax = max(weights)
    pmin = min(weights)
    dmax = max(g / w for g, w in zip(grid, weights))
    pref = pmax * (S1 / RATE) ** 3

    if pmin != 1 or pmax != Fraction(1416187, 10**6):
        ok_scalars = False
    if dmax != Fraction(10**6, 1416187):
        ok_scalars = False
    if pref != Fraction(45112655295431, 23149125000000):
        ok_scalars = False
    if not (Fraction(194878447, 10**8) < pref < Fraction(194878448, 10**8)):
        ok_scalars = False
    if not (pref / (RATE - 1) < 5):
        ok_scalars = False
    if not bool((arb(1) / (arb(57) / 40).log()).lower() > arb(282348) / 100000):
        ok_scalars = False

    # Saturated three-run stress point alpha = (0, 5/8, 1/40, 0) using explicit .upper().
    hs = [arb(1)]
    alphas = [arb(0), arb(5) / 8, arb(1) / 40, arb(0)]
    for alpha in alphas[:3]:
        hs.append(hs[-1] * (1 + (theta - 1) * (1 - alpha)))
    rds = [h * (1 - alpha) for alpha, h in zip(alphas, hs)]
    den_ub = (
        (alphas[0] * hs[0]).upper()
        + (alphas[3] * hs[3]).upper()
        + arb_pos_upper(theta * (rds[0] + rds[1] - rds[2]))
        + arb_pos_upper(rds[3] - rds[1] - rds[2])
    )
    if not bool(den_ub.upper() < (arb(351) / 1000 * hs[1]).lower()):
        ok_scalars = False

    chk.check(
        'Clauses (a) & (b3) theta bracket, exact height prefactor 45112655295431/23149125000000, DMAX, and saturated stress point',
        ok_scalars,
    )

    # Clause (c): Scoped 62 -> 138 -> 62 alternating true-trough pair cut.
    unit = Fraction(1, 500_000_000)
    peak = 1 + (S1 - 1) * (1 - Fraction(19, 160))
    highpeak = 1 + (S1 - 1) * (1 - Fraction(99, 200))
    target = Fraction(69979, 50000) ** 2
    h1 = target / highpeak
    l0 = (
        S1 * (1 - Fraction(19, 160) + 199 * unit)
        + Fraction(3, 25)
        - Fraction(99, 200) * h1
        + unit
    )
    l1 = S0 * h1 / 2 + Fraction(99, 200) * h1 - Fraction(3, 25) * (S1**2)
    rhs = peak * (1 + (S1 - 1) / 2) + (S1 - 1) * unit / 2

    ok_alt = (
        target - peak > 4 * unit
        and 1 - Fraction(3, 25) > (1 - Fraction(99, 200)) * peak + 199 * unit
        and l0 < l1
        and rhs < target
        and bool(
            ((arb(rhs.numerator) / rhs.denominator).sqrt()).upper()
            < (arb(69979) / 50000).lower()
        )
    )
    chk.check(
        'Clause (c) scoped 62 -> 138 -> 62 alternating cut H_2/H_0 < (69979/50000)^2',
        ok_alt,
    )


def build_transport_forms() -> tuple[
    list[Fraction],
    list[Fraction],
    list[list[Fraction]],
    list[list[list[Fraction]]],
]:
    """Reconstruct grid, weights, base inequalities, and all disjunctions in exact Fraction."""
    size = 2 * BLOCK + 3  # h0..h4, r0..r4, 1

    def zero_v() -> list[Fraction]:
        return [Fraction(0)] * size

    def basis(k: int) -> list[Fraction]:
        vec = [Fraction(0)] * size
        vec[k] = Fraction(1)
        return vec

    def add(u: list[Fraction], v: list[Fraction]) -> list[Fraction]:
        return [a + b for a, b in zip(u, v)]

    def sub(u: list[Fraction], v: list[Fraction]) -> list[Fraction]:
        return [a - b for a, b in zip(u, v)]

    def smul(c: Fraction, u: list[Fraction]) -> list[Fraction]:
        return [c * a for a in u]

    h = [basis(i) for i in range(BLOCK + 1)]
    r = [basis(BLOCK + 1 + i) for i in range(BLOCK + 1)]
    one = basis(size - 1)
    eps = smul(Fraction(1, FLOOR), one)

    grid = [Fraction(x, 100) for x in EXPECTED_GRID]
    weights = [Fraction(w, 10**6) for w in EXPECTED_W]

    base = [sub(r[i], h[i]) for i in range(BLOCK + 1)]
    base += [sub(sub(h[i + 1], h[i]), smul(S1 - 1, r[i])) for i in range(BLOCK)]

    choices: list[list[list[Fraction]]] = []
    # Type 1: adjacent and skipped-pair 2-run cross-products.
    for j in range(1, BLOCK):
        for i in range(max(0, j - 2), j):
            rise = smul(S1, sub(r[j], r[i]))
            first = add(sub(r[i + 1], h[j]), r[j])
            second = sub(
                add(
                    sub(
                        add(sub(sub(h[i + 1], h[j + 1]), h[i]), smul(S0, r[j])),
                        smul(S1 - 1, r[i]),
                    ),
                    r[j + 1],
                ),
                eps,
            )
            choices.append(
                [
                    sub(sub(h[j + 1], h[i + 1]), smul(Fraction(2), eps)),
                    first,
                    sub(first, rise),
                    second,
                    sub(second, rise),
                ]
            )

    # Type 2: multi-run signed products (width 2 and 3, including R_0 R_1 / R_2).
    for width in (2, 3):
        for ks in product(range(-2, 3), repeat=width):
            if ks[0] <= 0 or ks[-1] == 0 or min(ks) >= 0 or sum(map(abs, ks)) > 4:
                continue
            for i in range(BLOCK - width + 1):
                ds = [x - y for x, y in zip((*ks, 0), (0, *ks))]
                cof = zero_v()
                for j_idx, c_val in enumerate(ds):
                    if c_val > 0:
                        cof = add(
                            cof, smul(Fraction(c_val), sub(h[i + j_idx], r[i + j_idx]))
                        )
                e3 = zero_v()
                for j_idx, k_val in enumerate(ks):
                    if k_val > 0:
                        e3 = add(e3, smul(k_val * S1, r[i + j_idx]))
                    elif k_val < 0:
                        e3 = add(e3, smul(k_val * S0, r[i + j_idx]))
                e2 = zero_v()
                for j_idx, k_val in enumerate(ks):
                    if k_val == 0:
                        continue
                    at = i + j_idx
                    if k_val > 0:
                        l_bd = add(
                            add(sub(h[at], h[at + 1]), r[at + 1]),
                            smul(S0 - 1, r[at]),
                        )
                    else:
                        l_bd = add(
                            add(
                                add(sub(h[at], h[at + 1]), r[at + 1]),
                                smul(S1 - 1, r[at]),
                            ),
                            eps,
                        )
                    e2 = sub(e2, smul(Fraction(k_val), l_bd))
                opts = [
                    sub(sub(h[i + j_idx + 1], h[i + 1]), smul(Fraction(6), eps))
                    for j_idx, k_val in enumerate(ks)
                    if j_idx > 0 and k_val != 0
                ]
                for sm, sl in product((0, 1), repeat=2):
                    form = sub(sub(h[i + 1], cof), smul(Fraction(12), eps))
                    if sm:
                        form = sub(form, e3)
                    if sl:
                        form = sub(form, e2)
                    opts.append(form)
                choices.append(opts)

    return grid, weights, base, choices


def bin_forms(
    grid: list[Fraction], weights: list[Fraction], at: int, idx: int
) -> tuple[list[Fraction], list[list[Fraction]]]:
    """Return potential linear form and [lower_slack, upper_slack] for coordinate `at` in bin `idx`."""
    size = 2 * BLOCK + 3
    a, b = grid[idx], grid[idx + 1]
    h_vec = [Fraction(k == at) for k in range(size)]
    r_vec = [Fraction(k == BLOCK + 1 + at) for k in range(size)]
    left = [b * hv - rv for hv, rv in zip(h_vec, r_vec)]
    right = [rv - a * hv for hv, rv in zip(h_vec, r_vec)]
    inv_span = Fraction(1) / (b - a)
    pot = [
        (weights[idx] * lv + weights[idx + 1] * rv) * inv_span
        for lv, rv in zip(left, right)
    ]
    # Lower inequality (a*h - r <= 0) first, upper inequality (r - b*h <= 0) second.
    slacks = [[-x for x in right], [-x for x in left]]
    return pot, slacks


def check_certificate_and_spectral(
    chk: Checker,
) -> tuple[
    dict,
    list[Fraction],
    list[Fraction],
    list[list[Fraction]],
    list[list[list[Fraction]]],
    list[list[Fraction]],
]:
    """Reconstruct and verify all 64 decision trees, spectral rate D_*, and Lyapunov weights."""
    data = json.loads(CERT_PATH.read_text(encoding='utf-8'))
    ok_meta = (
        data.get('n') == BLOCK
        and data.get('minimum') == FLOOR
        and tuple(data.get('grid', ())) == EXPECTED_GRID
        and tuple(data.get('w', ())) == EXPECTED_W
        and len(data.get('trees', ())) == 8
        and all(len(row) == 8 for row in data.get('trees', ()))
    )
    grid, weights, base, choices = build_transport_forms()

    scale = 10**8
    rate4 = RATE**BLOCK
    nodes = 0
    leaves = 0
    max_leaf = Fraction(0)
    ok_trees = ok_meta
    costs: list[list[Fraction]] = [[Fraction(0)] * 8 for _ in range(8)]
    one = [Fraction(k == 2 * BLOCK + 2) for k in range(2 * BLOCK + 3)]

    def eval_tree(
        tree: object, rows: list[list[Fraction]], target: list[Fraction]
    ) -> Fraction:
        nonlocal nodes, leaves, max_leaf, ok_trees
        nodes += 1
        if isinstance(tree, list):
            if len(tree) != 2:
                ok_trees = False
                return rate4
            idx, children = tree
            if (
                not isinstance(idx, int)
                or not (0 <= idx < len(choices))
                or not isinstance(children, list)
                or len(children) != len(choices[idx])
            ):
                ok_trees = False
                return rate4
            best_child = Fraction(0)
            for child, cut in zip(children, choices[idx]):
                val = eval_tree(child, [*rows, cut], target)
                if val > best_child:
                    best_child = val
            return best_child
        if not isinstance(tree, dict) or 'y' not in tree:
            ok_trees = False
            return rate4
        leaves += 1
        rem = list(target)
        for ridx, y_val in tree['y']:
            if (
                not isinstance(ridx, int)
                or not (0 <= ridx < len(rows))
                or not isinstance(y_val, int)
                or y_val < 0
            ):
                ok_trees = False
                return rate4
            if y_val:
                mult = Fraction(y_val, scale)
                row = rows[ridx]
                rem = [a - mult * b for a, b in zip(rem, row)]
        upper = rem[-1] + sum(
            (rem[k] if rem[k] > 0 else Fraction(0)) * (1 << (k % (BLOCK + 1)))
            for k in range(2 * BLOCK + 2)
        )
        if not (upper < rate4):
            ok_trees = False
        if upper > max_leaf:
            max_leaf = upper
        return upper

    if ok_meta:
        for i in range(8):
            for j in range(8):
                fi, si = bin_forms(grid, weights, 0, i)
                fj, sj = bin_forms(grid, weights, BLOCK, j)
                fi_minus_one = [a - b for a, b in zip(fi, one)]
                rows = [fi_minus_one, *base, *si, *sj]
                costs[i][j] = eval_tree(data['trees'][i][j], rows, fj)

    if nodes != 3920 or leaves != 3187 or not (max_leaf < Fraction(4122946, 10**6)):
        ok_trees = False

    chk.check(
        f'Clause (b1) exact Fraction verification of transport1425.json ({nodes} nodes, {leaves} leaves, all < (57/40)^4)',
        ok_trees,
    )

    # Exact closed-walk spectral rate and fourth-power Lyapunov weights.
    best = Fraction(0)
    length = 1
    critical: list[int] = []
    for start in range(8):
        prev: dict[int, tuple[Fraction, list[int]]] = {start: (Fraction(1), [start])}
        for d_len in range(1, 9):
            prev = {
                j: max(
                    (val * costs[i][j], [*path, j]) for i, (val, path) in prev.items()
                )
                for j in range(8)
            }
            val, path = prev[start]
            if val**length > best**d_len:
                best, length, critical = val, d_len, path

    y_weights = [Fraction(1)] * 8
    for _ in range(7):
        y_weights = [
            max(
                Fraction(1),
                max(costs[i][j] ** length * y_weights[j] / best for j in range(8)),
            )
            for i in range(8)
        ]

    ctx.prec = 2500
    rho = (arb(best.numerator) / best.denominator) ** (arb(1) / (BLOCK * length))
    max_y = max(y_weights)
    max_z = (arb(max_y.numerator) / max_y.denominator) ** (arb(1) / length)
    restart_floor = arb(FLOOR) * max_z

    ok_spec = (
        length == 4
        and best == EXPECTED_D_STAR
        and critical == [1, 5, 6, 7, 1]
        and tuple(y_weights) == EXPECTED_Y
        and all(y >= 1 for y in y_weights)
        and all(
            costs[i][j] ** length * y_weights[j] <= best * y_weights[i]
            for i in range(8)
            for j in range(8)
        )
        and bool(
            (arb(1424623323407) / 10**12).upper() < rho.lower()
            and rho.upper() < (arb(1424623323408) / 10**12).lower()
        )
        and bool(restart_floor.upper() < (arb(2001877002) / 10**5).lower())
    )
    chk.check(
        'Clause (b2) exact spectral product D_* on 1->5->6->7->1, D_*^(1/16) = 1.424623323407..., all 8 Y_i weights, restart < 20018.77002',
        ok_spec,
    )
    return data, grid, weights, base, choices, costs


def check_empirical_noncyclic_and_four_trough(
    chk: Checker,
    quick: bool,
    data: dict,
    grid: list[Fraction],
    weights: list[Fraction],
    base: list[list[Fraction]],
    choices: list[list[list[Fraction]]],
    costs: list[list[Fraction]],
) -> None:
    """Empirical tree-walk check on non-cyclic orbits (down to x_0 = 1) and true-trough 4-tuples."""
    ctx.prec = 200
    ln2 = arb(2).log()
    grid_arb = [arb(g.numerator) / g.denominator for g in grid]
    w_arb = [arb(w.numerator) / w.denominator for w in weights]

    if quick:
        seeds = list(range(1, 2002, 2))
        seeds += [(1 << a) - 1 for a in (1, 2, 5, 10, 30, 80, 200, 1000, 5000)]
        h_targets = (20, 60, 200, 2000)
        tt_limit = 4000
    else:
        seeds = list(range(1, 40002, 2))
        seeds += [(1 << a) - 1 for a in range(1, 150)]
        seeds += [(1 << a) - 1 for a in (200, 500, 1000, 5000, 20000, 25000)]
        h_targets = (20, 60, 200, 2000, 20000, 25000)
        tt_limit = 20000

    for h_target in h_targets:
        for pct in (1, 3, 12, 25, 39, 41, 50, 60, 62, 70, 80, 90, 98):
            d_val = max(1, (h_target * (100 - pct)) // 100)
            a_bits = h_target - d_val
            u1 = (1 << a_bits) | 1
            seeds.append((u1 << d_val) - 1)
            u2 = ((1 << (a_bits + 1)) - 1) if a_bits > 0 else 1
            seeds.append((u2 << d_val) - 1)

    def eval_form(form: list[Fraction], vec: list[arb]) -> arb:
        acc = arb(0)
        for coeff, val in zip(form, vec):
            if coeff:
                acc += (arb(coeff.numerator) / coeff.denominator) * val
        return acc

    def bin_and_potential(h_val: arb, d_val: int) -> tuple[int, arb]:
        ratio = arb(d_val) / h_val
        for idx in range(8):
            a_pt, b_pt = grid_arb[idx], grid_arb[idx + 1]
            if (idx == 0 or not bool(ratio.upper() < a_pt.lower())) and (
                idx == 7 or not bool(ratio.lower() > b_pt.upper())
            ):
                pot = (
                    w_arb[idx] * (b_pt * h_val - d_val)
                    + w_arb[idx + 1] * (d_val - a_pt * h_val)
                ) / (b_pt - a_pt)
                return idx, pot
        msg = f'bin lookup failed for d={d_val}'
        raise RuntimeError(msg)

    ok_orbits = True
    tested = 0
    for x0 in seeds:
        xs = [x0]
        ds: list[int] = []
        cur = x0
        for _ in range(BLOCK):
            d_i, _, _, nxt = next_ordinary_head(cur)
            ds.append(d_i)
            xs.append(nxt)
            cur = nxt
        d_last, _, _, _ = next_ordinary_head(cur)
        ds.append(d_last)

        hs = [arb(x + 1).log() / ln2 for x in xs]
        b0, p0 = bin_and_potential(hs[0], ds[0])
        b4, p4 = bin_and_potential(hs[4], ds[4])
        scale_x = p0 if bool(p0.lower() > arb(FLOOR)) else arb(FLOOR)
        vec = (
            [h_i / scale_x for h_i in hs]
            + [arb(d_i) / scale_x for d_i in ds]
            + [arb(1)]
        )

        for f_base in base:
            if bool(eval_form(f_base, vec).lower() > arb(0)):
                ok_orbits = False
                break
        if not ok_orbits:
            break

        tree = data['trees'][b0][b4]
        while isinstance(tree, list):
            cidx, children = tree
            picked = -1
            for k_ch, cut in enumerate(choices[cidx]):
                if not bool(eval_form(cut, vec).lower() > arb(0)):
                    picked = k_ch
                    break
            if picked < 0:
                ok_orbits = False
                break
            tree = children[picked]
        if not ok_orbits:
            break

        q_ub = arb(costs[b0][b4].numerator) / costs[b0][b4].denominator
        if bool((p4 / scale_x).lower() > q_ub.upper()):
            ok_orbits = False
            break
        tested += 1

    chk.check(
        f'Clause (b) empirical non-cyclic tree walks ({tested} orbits starting from x_0 = 1 up to {25000 if not quick else 5000} bits)',
        ok_orbits and tested == len(seeds),
    )

    # True-trough 4-tuple determinant sign & H_3 >= H_1 + 4 => D > 0 empirical check.
    ok_tt = True
    tt_checked = 0
    tt_separated = 0
    for x0 in range(3, tt_limit, 4):
        res0 = next_true_trough(x0)
        if res0 is None:
            continue
        x1, a0, a1, m0, l0, c0, s0_val = res0
        res1 = next_true_trough(x1)
        if res1 is None:
            continue
        x2, _, a2, m1, l1, c1, s1_val = res1
        res2 = next_true_trough(x2)
        if res2 is None:
            continue
        x3, _, a3, m2, l2, c2, s2_val = res2
        if not (
            0 < c0 < (1 << s0_val)
            and (c0 & 1) == 1
            and 0 < c1 < (1 << s1_val)
            and (c1 & 1) == 1
            and 0 < c2 < (1 << s2_val)
            and (c2 & 1) == 1
        ):
            ok_tt = False
            break
        u_exp = l0 + l1 - l2
        v_exp = m0 + m1 - m2
        det = (1 << max(0, u_exp)) * (3 ** max(0, -v_exp)) * (a2**2) - (
            1 << max(0, -u_exp)
        ) * (3 ** max(0, v_exp)) * a0 * a3
        r0 = Fraction(a1 << l0, a0 * (3**m0))
        r1 = Fraction(a2 << l1, a1 * (3**m1))
        r2 = Fraction(a3 << l2, a2 * (3**m2))
        if (det > 0) != (r0 * r1 > r2) or (det == 0) != (r0 * r1 == r2):
            ok_tt = False
            break
        tt_checked += 1
        if x3 + 1 >= 16 * (x1 + 1):
            if det <= 0:
                ok_tt = False
                break
            tt_separated += 1

    chk.check(
        f'Clause (a) true-trough 4-tuple determinant checks ({tt_checked} tuples, {tt_separated} separated with H_3 >= H_1 + 4 and D > 0)',
        ok_tt and tt_checked > 0 and tt_separated > 0,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13760 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13760: four-trough elimination, 3,920-node / 3,187-leaf 57/40 transport certificate, spectral rate 1.424623323407..., and 62->138->62 cut.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.monotonic()
    print(f'L13760 checks [{"quick" if quick else "full"}]')

    check_scalar_guards_and_alternating_cut(chk)
    cert_bundle = check_certificate_and_spectral(chk)
    check_empirical_noncyclic_and_four_trough(chk, quick, *cert_bundle)

    print(f'Completed in {time.monotonic() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
