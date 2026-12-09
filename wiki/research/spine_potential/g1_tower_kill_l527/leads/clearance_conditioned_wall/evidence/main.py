#!/usr/bin/env python3
"""Independent re-derivation of the clearance-conditioned post-tape wall.

Written from the CARD statements
(`wiki/theory/g1_tower/L577_anchor_clearance_reduction/_index.md` clauses (A)-(F),
`wiki/theory/g1_tower/L578_clearance_financing_cap/_index.md` clauses (a),(b),(e),
`wiki/theory/g1_tower/L600_post_tape_universality/_index.md`'s inverse-cylinder
dictionary), importing nothing from any other driver.  The backward-block
rule deliberately takes the LARGEST admissible exponent, so the witnesses
produced here are different integers from any smallest-exponent run whenever
two exponents are admissible.

Two legs, every verdict exact integer arithmetic:

  * the wall construction end to end at two parameter sets --
    (d0=5, V=4, W=4) and (d0=12, V=30, W=1000) -- schedule realized and
    all-pd against the executed complete orbit, all CG clauses, the
    suffix-invariance equalities, the whole core tape-zero bit by bit, the
    inverse-cylinder identity and the DIV gauge at every core clock time,
    Lemma 3.1's mod-9 partition exhaustively plus a spread of replays with
    the depth-exactly-1 fact, Lemma 4.1 completions on three words, the
    Mersenne W_r embedding executed, and named mutation controls that must
    fire;
  * the PRELUDE CENSUS -- the obstruction-confirming leg: on the wall's own
    witnesses every transplantation-prelude anchor has depth exactly 1,
    every pd one has clearance <= 5 (measured <= 4), and ALL of them violate
    the threshold clause -- so a finite demand naming those indices is NOT
    realized, and the cofinality clause carries its block-support
    restriction.

Runs from its own directory with no arguments; writes only into ./output/;
prints PASS lines and exits 0 iff every check is green.  Expected runtime:
a few seconds.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path
from typing import Any

OUT_DIR = Path(__file__).resolve().parent / 'output'
RESULTS: dict[str, Any] = {}
FAILURES: list[str] = []


def check(name: str, condition: bool, detail: str = '') -> bool:
    """Record a failure if ``condition`` is false and return ``condition``."""
    if not condition:
        FAILURES.append(f'{name}: {detail}')
    return condition


# --------------------------------------------------------------------------
# L527 / L577 primitives, written straight from the card definitions.
# --------------------------------------------------------------------------


def T(x: int) -> int:
    """Shortcut T: (3x+1)/2 at odd x, x/2 at even x (L577 setting)."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x: int) -> int:
    """Checkpoint depth a = v_2(x+1) (L577 setting)."""
    n = x + 1
    d = 0
    while n % 2 == 0:
        n //= 2
        d += 1
    return d


def orbit(seed: int, until_value: int = 1, cap: int = 20_000_000) -> list[int]:
    """Iterate shortcut map ``T`` from ``seed`` until reaching ``until_value``."""
    xs = [seed]
    while xs[-1] != until_value:
        xs.append(T(xs[-1]))
        if len(xs) > cap:
            raise RuntimeError('orbit cap')
    return xs


def anchors_pd_Q(xs: list[int]) -> list[dict[str, Any]]:
    """Anchor rows with pd and clearance from the DEFINITIONS, not a table.

    pd(k) iff B_k = max_{j>=k} B_j with B_j = 3 a_j - 2 j  (L577 setting).
    Anchor = maximal-odd-run start (L577 run law).
    Q_r = D3(x_{e(r)}) = max(0, max_{anchors rho>e}[3 a_rho - 2(rho-e)])
    (L577 (B) closed anchor form).

    `xs` must end at the first 1: on the 1<->2 tail every later absolute
    score is smaller than the first 1's (times grow, depth is 1), so the
    suffix maxima over `xs` equal the suffix maxima over the infinite orbit.
    That fact is re-checked below as `tail_domination`.
    """
    a = [depth(x) for x in xs]
    B = [3 * a[t] - 2 * t for t in range(len(xs))]
    smax = [0] * len(xs)
    run = B[-1]
    for t in range(len(xs) - 1, -1, -1):
        run = max(run, B[t])
        smax[t] = run
    rows = []
    for t in range(len(xs)):
        if a[t] >= 1 and (t == 0 or a[t - 1] == 0):
            rows.append(
                {
                    'rho': t,
                    'd': a[t],
                    'e': t + a[t],
                    'm': (xs[t] + 1) >> a[t],
                    'B': B[t],
                    'pd': B[t] == smax[t],
                }
            )
    for i, row in enumerate(rows):
        row['Q'] = max(
            [0]
            + [
                3 * later['d'] - 2 * (later['rho'] - row['e'])
                for later in rows[i + 1 :]
            ]
        )
    return rows


def least_k_3d_le_2k(d: int) -> int:
    """Least k with 3^d <= 2^k, by exact integer comparison."""
    p = 3**d
    k = p.bit_length() - 1
    if (1 << k) < p:
        k += 1
    if not ((1 << (k - 1)) < p <= (1 << k)):
        raise AssertionError(f'bit-length bracket failed for d={d}, k={k}')
    return k


def minimal_lift(word: tuple[int, ...]) -> int:
    """Least positive integer realizing a finite shortcut parity word.

    Independent construction: forward bit-by-bit determination, verified by
    replay.  (Terras/Everett cylinder bijection, classical.)
    """
    r = 0
    for j in range(len(word)):
        for bit in (0, 1):
            cand = r + (bit << j)
            x, ok = cand, True
            for t in range(j + 1):
                if x % 2 != word[t]:
                    ok = False
                    break
                x = T(x)
            if ok:
                r = cand
                break
        else:  # pragma: no cover - the cylinder bijection forbids this
            raise RuntimeError('no lift')
    if r == 0:
        r = 1 << len(word)
    x = r
    for w in word:
        if x % 2 != w:
            raise AssertionError(f'minimal_lift replay failed: expected parity {w}')
        x = T(x)
    return r


# --------------------------------------------------------------------------
# The CG normal form clauses, re-derived on live orbits.
# --------------------------------------------------------------------------


def cg_clauses(rows: list[dict[str, Any]], lo: int, hi: int, V: int) -> dict[str, int]:
    """CG(V) clauses on pd-anchor rows[lo..hi] (all must be pd).

    Clause names: threshold, depth_floor (L578(a)), two_thirds /
    canonical-next-pd (L578(e)), reset_recursion (L577(C)), ra_identity +
    ra_cap + ra_thin (the R-A telescope with its pd-sparsity inequality).
    """
    sel = rows[lo : hi + 1]
    if not all(r['pd'] for r in sel):
        raise AssertionError('selection must be pd anchors')
    c = dict.fromkeys(
        (
            'threshold',
            'depth_floor',
            'two_thirds',
            'reset_recursion',
            'ra_identity',
            'ra_cap',
            'ra_thin',
            'canonical_attainer',
        ),
        0,
    )
    for i in range(len(sel) - 1):
        L, R = sel[i], sel[i + 1]
        tau = R['rho'] - L['e']
        Q = L['Q']
        c['threshold'] += check('cg.threshold', Q > V, f'Q={Q} V={V}')
        # L578(a): Q <= 5 d at a pd anchor  =>  d >= ceil(Q/5)
        c['depth_floor'] += check(
            'cg.depth_floor',
            5 * L['d'] >= Q and L['d'] >= -(-Q // 5),
            f'd={L["d"]} Q={Q}',
        )
        # L578(e)/(b): Q = 3 D - 2 tau with the NEXT PD ANCHOR as attainer
        c['two_thirds'] += check(
            'cg.two_thirds',
            3 * R['d'] - 2 * tau == Q and 3 * R['d'] > 2 * tau,
            f'Q={Q} D={R["d"]} tau={tau}',
        )
        # the attainer really is the earliest maximizer: no anchor strictly
        # between contributes the max, checked directly on the row list
        between = [r for r in rows if L['e'] < r['rho'] < R['rho']]
        c['canonical_attainer'] += check(
            'cg.canonical_attainer',
            all(3 * r['d'] - 2 * (r['rho'] - L['e']) < Q for r in between),
            f'between={[r["rho"] for r in between]}',
        )
    # L577(C) inclusive carry/reset over ALL anchors in the span
    span_lo, span_hi = sel[0]['rho'], sel[-1]['rho']
    all_idx = [i for i, r in enumerate(rows) if span_lo <= r['rho'] < span_hi]
    for i in all_idx:
        r, rn = rows[i], rows[i + 1]
        g = rn['rho'] - r['e']
        rhs = max(0, 3 * rn['d'] - 2 * g, rn['Q'] - 2 * (rn['d'] + g))
        c['reset_recursion'] += check(
            'cg.reset_recursion', r['Q'] == rhs, f'rho={r["rho"]}'
        )
    # (CG-RA) and (CG-thin) on every contiguous sub-stretch
    for a in range(len(sel) - 1):
        for b in range(a + 1, len(sel)):
            s = b - a
            qsum = sum(sel[h]['Q'] for h in range(a, b))
            dsum = sum(sel[h]['d'] for h in range(a, b + 1))
            span = sel[b]['rho'] - sel[a]['rho']
            c['ra_identity'] += check(
                'cg.ra_identity',
                qsum == 5 * dsum - 3 * sel[a]['d'] - 2 * sel[b]['d'] - 2 * span,
                f'a={a} b={b}',
            )
            c['ra_cap'] += check(
                'cg.ra_cap',
                qsum <= 3 * span + 3 * sel[b]['d'] - 3 * sel[a]['d'],
                f'a={a} b={b}',
            )
            c['ra_thin'] += check(
                'cg.ra_thin',
                3 * span > s * V - 3 * (sel[b]['d'] - sel[a]['d']),
                f'a={a} b={b}',
            )
    return c


def l577E_h1_iff_face(xs: list[int], rows: list[dict[str, Any]]) -> dict[str, int]:
    """Verify L577(E)'s finite face directly on ``xs`` and ``rows``.

    Every pd TIME sits in a pd-anchor block, and a run point of depth a
    there is pd iff 5a >= Q_r; min pd depth = ceil(Q/5).
    This is the leg the NF equivalence rests on; re-derived, not cited.
    """
    a = [depth(x) for x in xs]
    B = [3 * a[t] - 2 * t for t in range(len(xs))]
    smax, run = [0] * len(xs), B[-1]
    for t in range(len(xs) - 1, -1, -1):
        run = max(run, B[t])
        smax[t] = run
    pd_times = {t for t in range(len(xs)) if B[t] == smax[t]}
    owner = {}
    for row in rows:
        for t in range(row['rho'], row['e']):
            owner[t] = row
    out = {'pd_time_in_pd_block': 0, 'five_a_criterion': 0, 'min_pd_depth': 0}
    for t in sorted(pd_times):
        if t not in owner:  # initial even segment (L577 fence 1)
            continue
        row = owner[t]
        out['pd_time_in_pd_block'] += check(
            'l577E.pd_time_in_pd_block', row['pd'], f't={t}'
        )
    for t, row in owner.items():
        want = 5 * a[t] >= row['Q'] if row['pd'] else None
        if want is None:
            continue
        out['five_a_criterion'] += check(
            'l577E.five_a_criterion', (t in pd_times) == want, f't={t}'
        )
    for row in rows:
        if row['pd'] and row['Q'] > 0:
            depths_pd = [a[t] for t in range(row['rho'], row['e']) if t in pd_times]
            out['min_pd_depth'] += check(
                'l577E.min_pd_depth',
                bool(depths_pd) and min(depths_pd) == -(-row['Q'] // 5),
                f'rho={row["rho"]} Q={row["Q"]}',
            )
    return out


# --------------------------------------------------------------------------
# Lemma 1 (one coprime backward block) / Lemma 2 (suffix transplantation).
# --------------------------------------------------------------------------


def backward_block(z: int, pick_last: bool = True) -> tuple[int, int]:
    """Lemma 1, re-derived: e in 2..7 with (2^e z - 1)/3 an odd 3-adic unit.

    `pick_last=True` takes the LARGEST admissible e; `False` the smallest.
    """
    if z % 2 != 1 or z % 3 == 0:
        raise AssertionError(f'backward_block requires odd 3-adic unit, got {z}')
    ok = []
    for e in range(2, 8):
        num = (1 << e) * z - 1
        if num % 3 == 0:
            w = num // 3
            if w % 2 == 1 and w % 3:
                ok.append((e, w))
    if not ok:
        raise AssertionError('Lemma 1 failed')
    e, w = ok[-1] if pick_last else ok[0]
    x = w
    for _ in range(e):
        x = T(x)
    if x != z:
        raise AssertionError(f'backward_block replay mismatch: got {x}, expected {z}')
    return w, e


def transplant(target: int, pick_last: bool = True) -> dict[str, Any]:
    """Lemma 2, re-derived: back up until 3^J > y, then check post-tape."""
    if target % 2 != 1 or target % 3 == 0:
        raise AssertionError(f'transplant requires odd 3-adic unit, got {target}')
    z, s, J, p3, exps = target, 0, 0, 1, []
    prev = None
    while p3 <= target:
        prev = (z, s, J)
        z, e = backward_block(z, pick_last)
        exps.append(e)
        s += e
        J += 1
        p3 *= 3
    if prev is None:
        raise AssertionError('transplant loop did not execute')
    return {
        'seed': z,
        'time': s,
        'blocks': J,
        'exponents': exps,
        'seed_bits': z.bit_length(),
        'prev_seed_bits': prev[0].bit_length(),
        'prev_time': prev[1],
        'prod_bound_holds': z < ((1 << s) * target) // p3 + 1,
        'post_tape': z.bit_length() <= s,
        'prev_post_tape': prev[0].bit_length() <= prev[1],
    }


# --------------------------------------------------------------------------
# The DIV gauge and the inverse-cylinder dictionary.
# --------------------------------------------------------------------------


def gauge_and_cylinder(seed: int, xs: list[int], upto: int) -> dict[str, Any]:
    """Verify the inverse-cylinder identity and compute the DIV gauge.

    Gamma_k = (3^{O_k}+C_k)/2^k with C_{k+1}=3^{w_k}C_k + w_k 2^k, plus the
    inverse-cylinder identity 2^k x_k = 3^{O_k} seed + C_k (L600).
    """
    C, ones = 0, 0
    dict_ok, gauge = 0, []
    for k in range(upto + 1):
        dict_ok += check(
            'cyl.identity', (1 << k) * xs[k] == 3**ones * seed + C, f'k={k}'
        )
        gauge.append((3**ones + C, 1 << k))
        if k < upto:
            w = xs[k] % 2
            C = (3 if w else 1) * C + (w << k)
            ones += w
    return {'identity_checks': dict_ok, 'gauge': gauge}


def gauge_min_over(
    gauge: list[tuple[int, int]], lo: int, hi: int, W: int
) -> dict[str, Any]:
    """Check ``num > W * den`` across ``[lo, hi]`` and record the minimum floor."""
    worst, worst_at, n = None, -1, 0
    for k in range(lo, hi + 1):
        num, den = gauge[k]
        n += check('div.gauge', num > W * den, f'k={k}')
        fl = num // den
        if worst is None or fl < worst:
            worst, worst_at = fl, k
    return {
        'checks': n,
        'min_floor': worst,
        'min_at': worst_at,
        'threshold': W,
        'start': lo,
        'end': hi,
    }


# --------------------------------------------------------------------------
# The completion lemma: a finite word completed to a power of two.
# --------------------------------------------------------------------------


def completion(word: tuple[int, ...]) -> dict[str, Any]:
    """Completion lemma, re-derived: z realizing `word` with T^N(z) = 2^h.

    The group order ord_{3^O}(2) = 2*3^(O-1) is re-derived here instead of
    assumed, and the resulting h is verified by replaying the whole word.
    """
    C, ones = 0, 0
    for k, w in enumerate(word):
        C = (3 if w else 1) * C + (w << k)
        ones += w
    N = len(word)
    if ones < 1:
        raise AssertionError('completion word must contain at least one odd step')
    check('completion.carry_coprime_3', C % 3 != 0, f'C%3={C % 3}')
    mod = 3**ones
    order = 2 * 3 ** (ones - 1)
    check('completion.order_formula', pow(2, order, mod) == 1, '2^order != 1')
    check(
        'completion.order_is_exact',
        all(pow(2, order // p, mod) != 1 for p in (2, 3) if order % p == 0),
        'order not minimal',
    )
    # solve 2^(N+h) = C mod 3^O by 3-adic lifting, digit by digit
    e = 0 if C % 3 == 1 else 1
    for k in range(1, ones):
        per, m = 2 * 3 ** (k - 1), 3 ** (k + 1)
        cand = [e + t * per for t in range(3) if pow(2, e + t * per, m) == C % m]
        if len(cand) != 1:
            raise AssertionError(
                f'3-adic lifting expected unique candidate, got {cand}'
            )
        e = cand[0]
    check('completion.dlog', pow(2, e, mod) == C % mod, 'dlog wrong')
    h = (e - N) % order
    while (1 << (N + h)) <= C:
        h += order
    num = (1 << (N + h)) - C
    check('completion.divisible', num % mod == 0, '3^O does not divide')
    z = num // mod
    x = z
    replay_ok = True
    for w in word:
        if x % 2 != w:
            replay_ok = False
            break
        x = T(x)
    check('completion.replay', replay_ok, 'word not realized')
    check('completion.endpoint', x == (1 << h), f'endpoint {x.bit_length()} bits')
    return {
        'N': N,
        'O': ones,
        'order': order,
        'h': h,
        'z_bits': z.bit_length(),
        'endpoint_is_power_of_two': x == (1 << h),
    }


# --------------------------------------------------------------------------
# The wall construction, run end to end at chosen (V, W, L).
# --------------------------------------------------------------------------


def wall_instance(d0: int, levels: int, V: int, W: int, label: str) -> dict[str, Any]:
    """Run the clearance-conditioned wall construction at parameters ``(d0, levels, V, W)``."""
    depths = [d0]
    for _ in range(levels):
        depths.append(least_k_3d_le_2k(depths[-1]))
    word = tuple(bit for d in depths for bit in (*([1] * d), 0))

    # score monotonicity, symbolically on this schedule
    r, sc = 0, []
    for d in depths:
        sc.append(3 * d - 2 * r)
        r += d + 1
    check(
        f'{label}.scores_strictly_decrease',
        all(b < a for a, b in itertools.pairwise(sc)),
        str(sc),
    )

    seed = minimal_lift(word)
    xs = orbit(seed)
    rows = anchors_pd_Q(xs)
    check(
        f'{label}.schedule_realized',
        [r0['d'] for r0 in rows[: len(depths)]] == depths,
        f'{[r0["d"] for r0 in rows[: len(depths)]]} vs {depths}',
    )
    check(
        f'{label}.schedule_all_pd',
        all(r0['pd'] for r0 in rows[: len(depths)]),
        'not all pd',
    )
    # tail domination: the first 1's score beats every later tail score
    tail_first = 3 * 1 - 2 * (len(xs) - 1)
    check(
        f'{label}.tail_domination',
        tail_first < sc[-1] and tail_first - 4 < tail_first,
        'tail',
    )

    base_cg = cg_clauses(rows, 1, len(depths) - 1, V)

    y = xs[rows[1]['rho']]
    check(f'{label}.y_is_3adic_unit', y % 2 == 1 and y % 3 == 1, f'y%3={y % 3}')
    mv = transplant(y)
    check(f'{label}.post_tape', mv['post_tape'], 'bitlength > s')
    check(
        f'{label}.short_mutation_fires',
        not mv['prev_post_tape'],
        'one-block-short mutation did NOT fire',
    )

    mxs = orbit(mv['seed'])
    check(f'{label}.transplant_lands', mxs[mv['time']] == y, 'target missed')
    check(f'{label}.entered_from_even', mxs[mv['time'] - 1] == 2 * y, 'odd entry')
    mrows = anchors_pd_Q(mxs)
    idx = [i for i, r0 in enumerate(mrows) if r0['rho'] == mv['time']]
    check(f'{label}.target_is_anchor', len(idx) == 1, 'target not an anchor')
    start = idx[0]
    check(
        f'{label}.anchor_index_shift',
        start == mv['blocks'],
        f'{start} != {mv["blocks"]}',
    )

    moved_cg = cg_clauses(mrows, start, start + len(depths) - 2, V)

    # suffix invariance, recomputed from the two independent orbits
    inv = 0
    for k, (o, s2) in enumerate(
        zip(rows[1 : len(depths)], mrows[start : start + len(depths) - 1])
    ):
        inv += check(
            f'{label}.suffix_shift',
            s2['rho'] == mv['time'] + o['rho'] - rows[1]['rho'],
            f'k={k}',
        )
        for key in ('d', 'm', 'pd', 'Q'):
            inv += check(f'{label}.suffix_{key}', s2[key] == o[key], f'k={k}')

    # zero tape over the whole core, bit by bit
    core_lo = mrows[start + 1]['rho']
    core_hi = mrows[start + len(depths) - 2]['e']
    zero = all(((mv['seed'] >> k) & 1) == 0 for k in range(core_lo, core_hi + 1))
    check(f'{label}.core_tape_zero', zero, 'nonzero tape digit in core')
    check(
        f'{label}.eta_zero_from_bitlength',
        mv['seed'].bit_length() <= mv['time'],
        'tape not exhausted by s',
    )

    gc = gauge_and_cylinder(mv['seed'], mxs, core_hi)
    div = gauge_min_over(gc['gauge'], core_lo, core_hi, W)

    weld_cg = cg_clauses(mrows, start + 1, start + len(depths) - 2, V)

    return {
        'label': label,
        'd0': d0,
        'V': V,
        'W': W,
        'depths': depths,
        'word_length': len(word),
        'scheduled_scores': sc,
        'base_seed_bits': seed.bit_length(),
        'base_reaches_one_at': len(xs) - 1,
        'base_cg': base_cg,
        'y_bits': y.bit_length(),
        'transplant': {k: v for k, v in mv.items() if k != 'seed'},
        'moved_seed_bits': mv['seed'].bit_length(),
        'moved_reaches_one_at': len(mxs) - 1,
        'moved_cg': moved_cg,
        'weld_cg': weld_cg,
        'suffix_invariance_checks': inv,
        'core_start': core_lo,
        'core_end': core_hi,
        'core_tape_zero': zero,
        'cylinder_identity_checks': gc['identity_checks'],
        'finite_DIV': div,
        'Q_values': [rows[i]['Q'] for i in range(1, len(depths) - 1)],
    }


# --------------------------------------------------------------------------
# The W_r control: the Mersenne embedding, executed (never asserted).
# --------------------------------------------------------------------------


def wr_mersenne_embedding(q: int) -> dict[str, Any]:
    """Execute the Mersenne ``W_r`` embedding for odd ``q``.

    For odd q: T^{2q}(2^{2q}-1) = 9^q - 1, and three halvings give
    (9^q-1)/8 at time 2q+3 > 2q = bitlength(2^{2q}-1).
    """
    M = (1 << (2 * q)) - 1
    x, steps = M, 0
    for _ in range(2 * q + 3):
        x = T(x)
        steps += 1
    y = (9**q - 1) // 8
    return {
        'q': q,
        'q_odd': q % 2 == 1,
        'M_bitlength': M.bit_length(),
        'window_start': 2 * q + 3,
        'reaches_y_at_2q_plus_3': x == y,
        'v2_9q_minus_1_is_3': (9**q - 1) % 8 == 0 and ((9**q - 1) // 8) % 2 == 1,
        'post_tape': 2 * q + 3 > M.bit_length(),
        'eta_zero_past_bitlength': (M >> M.bit_length()) == 0,
        'steps': steps,
    }


# --------------------------------------------------------------------------
# The prelude census: the obstruction-confirming leg.
# --------------------------------------------------------------------------


def census_instance(d0: int, levels: int, V: int, pick_last: bool) -> dict[str, Any]:
    """Run the prelude census on a transplanted staircase schedule."""
    label = f'census(d0={d0},lv={levels},pick_last={pick_last})'
    depths = [d0]
    for _ in range(levels):
        depths.append(least_k_3d_le_2k(depths[-1]))
    word = tuple(bit for d in depths for bit in (*([1] * d), 0))
    z = minimal_lift(word)
    base = orbit(z)
    brows = anchors_pd_Q(base)
    y = base[brows[1]['rho']]

    mv = transplant(y, pick_last)
    seed, s, J = mv['seed'], mv['time'], mv['blocks']
    xs = orbit(seed)
    check(f'{label}.transplant_lands', xs[s] == y, 'target missed')
    rows = anchors_pd_Q(xs)
    start = next(i for i, r in enumerate(rows) if r['rho'] == s)
    check(f'{label}.one_anchor_per_block', start == J, f'{start} != {J}')

    prelude = rows[:start]
    core = rows[start + 1 : start + len(depths) - 1]
    pd_pre = [r for r in prelude if r['pd']]
    viol = [r for r in pd_pre if r['Q'] <= V]
    depth1 = [r for r in pd_pre if r['d'] == 1]
    maxq = max((r['Q'] for r in pd_pre), default=0)

    # the obstruction itself, checked: every prelude anchor has depth
    # exactly 1 (Lemma 1's corollary), every pd one has Q <= 5 (L578(a) at
    # d = 1), and ALL of them violate the threshold clause Q > V
    check(
        f'{label}.prelude_all_depth1',
        all(r['d'] == 1 for r in prelude),
        f'{len(prelude)} anchors',
    )
    check(
        f'{label}.pd_prelude_all_depth1',
        len(depth1) == len(pd_pre),
        f'{len(depth1)} of {len(pd_pre)}',
    )
    check(f'{label}.pd_prelude_Q_le_5', maxq <= 5, f'maxQ={maxq}')
    check(
        f'{label}.all_pd_prelude_violate_threshold',
        len(viol) == len(pd_pre),
        f'{len(viol)} of {len(pd_pre)}',
    )

    total = len([r for r in rows if r['rho'] <= core[-1]['e']])
    return {
        'd0': d0,
        'levels': levels,
        'V': V,
        'pick_last': pick_last,
        'blocks_J': J,
        's': s,
        'seed_bits': seed.bit_length(),
        'y_bits': y.bit_length(),
        'prelude_anchors': len(prelude),
        'prelude_pd_anchors': len(pd_pre),
        'prelude_pd_depth1': len(depth1),
        'prelude_pd_max_Q': maxq,
        'prelude_pd_threshold_violations': len(viol),
        'core_anchors': len(core),
        'anchors_up_to_core_end': total,
        'cg_density': [len(core), total],
    }


def main() -> None:
    """Run all clearance-conditioned wall legs, write JSON report, and summarize."""
    # -- leg 1: the wall construction at two parameter sets
    RESULTS['wall_instances'] = {}
    small = wall_instance(d0=5, levels=5, V=4, W=4, label='params_a')
    RESULTS['wall_instances']['params_a'] = small
    big = wall_instance(d0=12, levels=5, V=30, W=1000, label='params_b')
    RESULTS['wall_instances']['params_b'] = big

    # L577(E)'s finite face on the small transplanted orbit (all pd times)
    xs = orbit(
        minimal_lift(
            tuple(bit for d in [5, 8, 13, 21, 34, 54] for bit in (*([1] * d), 0))
        )
    )
    RESULTS['l577E_face'] = l577E_h1_iff_face(xs, anchors_pd_Q(xs))

    # -- Lemma 1's mod-9 partition, exhaustively over the six unit classes
    mod9 = {}
    for u in (1, 2, 4, 5, 7, 8):
        adm = []
        for e in range(2, 8):
            # class-independent admissibility, symbolically over z = u mod 9
            if ((1 << e) * u - 1) % 3 == 0 and ((1 << e) * u - 1) % 9 != 0:
                adm.append(e)
        mod9[u] = adm
        check('lem1.two_exponents', len(adm) == 2, f'u={u} adm={adm}')
    RESULTS['mod9_admissible'] = mod9

    # a spread of independent Lemma 1 replays with the depth-exactly-1 fact
    reps = 0
    for z in range(5, 4000, 2):
        if z % 3 == 0:
            continue
        w, e = backward_block(z)
        x = w
        for _ in range(e):
            x = T(x)
        reps += check('lem1.replay', x == z and depth(w) == 1, f'z={z}')
    RESULTS['lemma1_replays'] = reps

    # -- the completion lemma on three words
    RESULTS['completion'] = {
        'word_1^5_0_1^8_0': completion(tuple([1] * 5 + [0] + [1] * 8 + [0])),
        'word_1^3_0_1^5_0_1^2_0': completion(
            tuple([1] * 3 + [0] + [1] * 5 + [0] + [1] * 2 + [0])
        ),
        'word_1_0_1_0_1_0_0': completion((1, 0, 1, 0, 1, 0, 0)),
    }

    # -- W_r Mersenne embedding, executed
    RESULTS['wr_mersenne_embedding'] = [wr_mersenne_embedding(q) for q in (397, 6157)]

    # -- named mutation controls
    mut = {}
    # (m1) wrong reset constant in (stairs): Q_i = 3 d_{i+1} - 1 must fail
    mut['wrong_tau_constant_fails'] = all(
        q != 3 * d - 1 for q, d in zip(small['Q_values'], small['depths'][2:])
    )
    # (m2) depth floor with 4 instead of 5 must fail somewhere (near-critical)
    mut['four_in_place_of_five_fails'] = any(
        4 * dl < q for q, dl in zip(small['Q_values'], small['depths'][1:])
    )
    # (m3) dropping the 3^J > y cutoff by one block must break post-tape
    mut['one_block_short_fails'] = not small['transplant']['prev_post_tape']
    mut['one_block_short_fails_fresh'] = not big['transplant']['prev_post_tape']
    # (m4) an even q must break the W_r embedding (v2(9^q-1) > 3)
    mut['even_q_breaks_wr'] = ((9**398 - 1) // 8) % 2 == 0
    RESULTS['mutations'] = mut
    for k, v in mut.items():
        check(f'mutation.{k}', v, 'control did not fire')

    # -- leg 2: the prelude census (the obstruction-confirming leg)
    RESULTS['prelude_census'] = []
    for d0, levels, V, pick_last in [
        (5, 5, 4, False),  # the smallest-exponent rule's own witness
        (5, 5, 4, True),  # same schedule, largest-exponent rule
        (5, 6, 4, False),  # one more staircase level: L grows
        (5, 7, 4, False),  # two more levels
        (12, 5, 30, True),  # the fresh parameters
    ]:
        RESULTS['prelude_census'].append(census_instance(d0, levels, V, pick_last))
    # the recorded headline row: 87 of 89 prelude anchors pd, all depth 1,
    # all with Q <= 4, all violating CG(4)'s threshold clause
    row1 = RESULTS['prelude_census'][0]
    check(
        'census.headline_row',
        row1['blocks_J'] == 89
        and row1['prelude_pd_anchors'] == 87
        and row1['prelude_pd_depth1'] == 87
        and row1['prelude_pd_max_Q'] <= 4
        and row1['prelude_pd_threshold_violations'] == 87,
        str(row1),
    )
    # CG-density strictly falls as the schedule lengthens (cross-multiplied)
    d5, d6, d7 = (RESULTS['prelude_census'][i]['cg_density'] for i in (0, 2, 3))
    check(
        'census.density_falls',
        d5[0] * d6[1] > d6[0] * d5[1] and d6[0] * d7[1] > d7[0] * d6[1],
        f'{d5} {d6} {d7}',
    )

    RESULTS['status'] = 'PASS' if not FAILURES else 'FAIL'
    RESULTS['failures'] = FAILURES
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / 'wall_results.json').write_text(
        json.dumps(RESULTS, indent=2, sort_keys=True) + '\n'
    )

    print(f'CLEARANCE-CONDITIONED WALL EVIDENCE {RESULTS["status"]}')
    print(f'  failures: {len(FAILURES)}')
    for f in FAILURES[:20]:
        print(f'   - {f}')
    for name, inst in RESULTS['wall_instances'].items():
        print(
            f'  [{"PASS" if not FAILURES else "SEE FAILURES"}] {name}: '
            f'd0={inst["d0"]} V={inst["V"]} W={inst["W"]} '
            f'depths={inst["depths"]} Q={inst["Q_values"]}'
        )
        print(
            f'    base seed {inst["base_seed_bits"]} bits -> 1 at '
            f'{inst["base_reaches_one_at"]}; moved seed '
            f'{inst["moved_seed_bits"]} bits, s={inst["transplant"]["time"]}, '
            f'blocks={inst["transplant"]["blocks"]}'
        )
        print(
            f'    core [{inst["core_start"]},{inst["core_end"]}] tape-zero='
            f'{inst["core_tape_zero"]}; DIV checks={inst["finite_DIV"]["checks"]} '
            f'min_floor={inst["finite_DIV"]["min_floor"]} > W={inst["W"]}'
        )
        print(
            f'    cylinder-identity checks={inst["cylinder_identity_checks"]}; '
            f'suffix-invariance checks={inst["suffix_invariance_checks"]}'
        )
    print(f'  L577(E) face: {RESULTS["l577E_face"]}')
    print(f'  mod-9 admissible exponents: {RESULTS["mod9_admissible"]}')
    print(f'  Lemma 1 replays (depth exactly 1): {RESULTS["lemma1_replays"]}')
    for k, v in RESULTS['completion'].items():
        print(
            f'  completion {k}: h={v["h"]} z_bits={v["z_bits"]} '
            f'pow2={v["endpoint_is_power_of_two"]}'
        )
    for row in RESULTS['wr_mersenne_embedding']:
        print(
            f'  W_r q={row["q"]}: M bits={row["M_bitlength"]} '
            f'window={row["window_start"]} reaches_y={row["reaches_y_at_2q_plus_3"]} '
            f'post_tape={row["post_tape"]}'
        )
    print(f'  mutations: {RESULTS["mutations"]}')
    print(
        '  prelude census (J = blocks, pd_pre = prelude pd anchors, d1 = of'
        ' those depth 1, viol = threshold violations):'
    )
    for r in RESULTS['prelude_census']:
        dens = r['cg_density']
        print(
            f'    d0={r["d0"]} lv={r["levels"]} V={r["V"]} '
            f'pick_last={r["pick_last"]}: J={r["blocks_J"]} '
            f'pd_pre={r["prelude_pd_anchors"]} d1={r["prelude_pd_depth1"]} '
            f'maxQ={r["prelude_pd_max_Q"]} '
            f'viol={r["prelude_pd_threshold_violations"]} '
            f'core={r["core_anchors"]} tot={r["anchors_up_to_core_end"]} '
            f'density={dens[0]}/{dens[1]}'
        )
    if FAILURES:
        print(f'FAIL: {len(FAILURES)} check(s) failed')
        sys.exit(1)
    print(
        'PASS: wall construction at both parameter sets, all CG clauses, '
        'tape-zero cores, DIV gauge, Lemma 1/Lemma 2, completions, W_r '
        'embedding, mutation controls, and the prelude census'
    )


if __name__ == '__main__':
    main()
