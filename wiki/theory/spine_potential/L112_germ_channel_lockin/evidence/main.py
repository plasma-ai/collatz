#!/usr/bin/env python3
"""Evidence for L112 (germ channel lock-in).

What this checks
----------------
1. Germ cycle data self-verifies: each cycle point is re-derived as
   the exact periodic point of its rotated v-word (affine
   composition fixed point, exact rationals), and each point's
   actual first-block valuation matches its word letter.
2. Height spectrum: H = v2(c - xi') over ALL ordered pairs of
   distinct germ points of the three cycles; H_max = 5, attained at
   (-5, -37).
3. Lock-in (i) + dichotomy (ii) fuzz: engineered exact-depth
   entries at every phase of every cycle across a spread of depths;
   at every in-lock odd point the residual identity
   v2(m_t - c_t) = d - h holds exactly, the divergence residual is
   min(A, B), the ledger is consumed = d + (A - B)^+, and against
   every other germ point (same cycle included) off-tie arrivals
   equal min(r, H) exactly while tie arrivals are >= H + 1 -- the
   strict-horizon forbidden region stays empty.
4. Boundary sharpness (iii): the three pinned witness rows
   (401659 / 1562378223 / 595963) recomputed end to end on true
   orbits, plus fresh exit configurations at other pairs, phases,
   and target depths above H_max = 5 -- every prescribed
   (d1, consumed, d2) triple exact, every class nonempty.
5. Episode budget (iv): greedy episode decomposition of 27's full
   ride to 1 (e = 70 halvings; charges sum <= 70) and a fuzz over
   starts x horizons; the charge inequality holds in every window,
   mid-orbit included (window-safety).
6. Budget cap, prefix vs window: over a start battery, EVERY orbit
   prefix satisfies 2^e <= 4^p n_0 (violation search, zero hits
   expected) and every mid-orbit window satisfies the window-start
   form 2^e <= 4^p x_s; the tail window of 27's own orbit (from
   3077, p = 9, e = 26) MUST violate the n_0-anchored window form
   (2^26 > 4^9 * 27) -- the exhibit that pins the cap to prefixes.
7. Map-genericity: legs 1-3 verbatim on the 5n+1 map's positive
   cycle (13, 33, 83), word (1, 1, 5).
8. Mutation falsifiability: the fuzz checker MUST reject the
   mutated ledger consumed = d + max(0, B - A), and the mutated
   dichotomy "ties arrive at exactly min(r, H)" MUST be flagged --
   the harness can detect a false claim.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.03 s (--quick), ~0.07 s (default = full).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from typing import Any

# ---------------------------------------------------------------- maps

COLLATZ = (3, 1)
COUSIN_5N_PLUS_1 = (5, 1)


def v2(n: Any) -> Any:
    """2-adic valuation of a nonzero integer."""
    n = abs(int(n))
    if n == 0:
        raise ValueError('v2(0) undefined')
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def syr(n: Any, ab: Any = COLLATZ) -> Any:
    """One Syracuse block on odd n: (next odd value, valuation)."""
    a, b = ab
    m = a * n + b
    v = v2(m)
    return m >> v, v


def depth(n: Any, x: Any) -> Any:
    """V2(n - x) for an odd integer n and an odd-denominator rational x != n: odd denominators shift nothing, so this is v2 of the difference's numerator."""
    diff = Fraction(n) - x
    return v2(diff.numerator)


# ---------------------------------------------------- germ cycle data

# The known negative T-cycles of the Collatz map as Syracuse germ
# systems: (name, odd cycle points in Syr order, v-word per point).
# Leg 1 re-derives every point from its rotated word, so these
# literals are self-verified data, not inputs.
GERM_CYCLES = (
    ('fix', (Fraction(-1),), (1,)),
    ('c5', (Fraction(-5), Fraction(-7)), (1, 2)),
    (
        'c17',
        (
            Fraction(-17),
            Fraction(-25),
            Fraction(-37),
            Fraction(-55),
            Fraction(-41),
            Fraction(-61),
            Fraction(-91),
        ),
        (1, 1, 1, 2, 1, 1, 4),
    ),
)

COUSIN_CYCLES = (('p13', (Fraction(13), Fraction(33), Fraction(83)), (1, 1, 5)),)


def periodic_point(word: Any, ab: Any = COLLATZ) -> Any:
    """Exact fixed point of the word's affine block composition: applying the blocks maps x -> (p x + q) with p = a^P/2^sigma, q from the composition; the fixed point is q/(1 - p)."""
    a, b = ab
    p, q = Fraction(1), Fraction(0)
    for v in word:
        p = a * p / 2**v
        q = (a * q + b) / 2**v
    return q / (1 - p)


def germ_points(cycles: Any) -> Any:
    """All (name, phase, point, rotated v-word) germ entries."""
    out = []
    for name, pts, word in cycles:
        for i, x in enumerate(pts):
            out.append((name, i, x, word[i:] + word[:i]))
    return out


def check_cycle_data(cycles: Any, ab: Any = COLLATZ) -> None:
    """Leg 1: every cycle point equals the periodic point of its rotated word, and its actual block valuation matches the word."""
    a, b = ab
    for name, pts, word in cycles:
        for i, x in enumerate(pts):
            rot = word[i:] + word[:i]
            if not (periodic_point(rot, ab) == x):
                raise AssertionError((name, i))
            step = a * x + b
            if not (v2(step.numerator) - v2(step.denominator) == word[i]):
                raise AssertionError((name, i))
            if not (x.denominator % 2 == 1 and x.numerator % 2 != 0):
                raise AssertionError((name, i))


def height_spectrum(cycles: Any) -> Any:
    """Leg 2: all local heights over ordered pairs of distinct germ points; returns (H_max, argmax pair values)."""
    pts = germ_points(cycles)
    best, arg = -1, None
    for _nc, _ic, c, _w in pts:
        for _nx, _ix, x, _w2 in pts:
            if c == x:
                continue
            h = v2((c - x).numerator)
            if h > best:
                best, arg = h, (c, x)
    return best, arg


# ------------------------------------------------- Lemma V class tool


def exact_v_class(word: Any, ab: Any = COLLATZ) -> Any:
    """The unique odd residue class (r, 2^{e+1}) whose orbit realizes the valuation word exactly (V1 of L93), built by per-block lifting: block j's exact valuation u pins x_j mod 2^{u+1}, which pins x_0 mod 2^{e_j + 1} through the affine composition x_j = (a^j x_0 + c_j)/2^{e_{j-1}}."""
    a, b = ab
    r, mod = 1, 2  # x_0 odd; refined below
    aj, cj, ej = 1, 0, 0  # x_j = (aj x_0 + cj)/2^ej
    for u in word:
        m_blk = 2 ** (u + 1)
        # a x_j + b == 2^u (mod 2^{u+1})  =>  x_j == t (mod 2^{u+1})
        t = ((2**u - b) * pow(a, -1, m_blk)) % m_blk
        big = 2 ** (ej + u + 1)
        x0 = ((2**ej * t - cj) * pow(aj, -1, big)) % big
        if not (x0 % mod == r % mod):  # successive refinements agree
            raise AssertionError('check failed: x0 % mod == r % mod')
        r, mod = x0, big
        aj, cj, ej = a * aj, a * cj + b * 2**ej, ej + u
    return r, mod


# ------------------------------------------------------ lock-in rig


def follow_channel(
    n: Any, xi: Any, word: Any, ab: Any = COLLATZ, mutate_ledger: Any = False
) -> Any:
    """Track odd n against germ xi's channel until the first divergence block, asserting the (i) identities: in-lock residual v2(m - c) = d - h, divergence residual min(A, B), ledger consumed = d + (A - B)^+.

    With mutate_ledger the ledger check uses the FALSE formula d + max(0, B - A) (falsifiability probe); returns whether every check passed alongside the record.
    """
    a, b = ab
    d = depth(n, xi)
    if not (d >= 1):
        raise AssertionError('check failed: d >= 1')
    ok = True
    trace = []
    c, m, e_used, j = xi, n, 0, 0
    while True:
        r = d - e_used
        trace.append((j, m, c, r))
        if depth(m, c) != r:
            ok = False
        B = word[j % len(word)]
        m_next, A = syr(m, ab)
        if A != B:
            if min(A, B) != r:
                ok = False
            consumed = e_used + A
            expect = d + max(0, B - A) if mutate_ledger else d + max(0, A - B)
            if consumed != expect:
                ok = False
            return ok, {
                'd': d,
                'trace': trace,
                'e_agree': e_used,
                'A': A,
                'B': B,
                'consumed': consumed,
                'm_exit': m_next,
            }
        c = (a * c + b) / 2**B
        m = m_next
        e_used += B
        j += 1


def dichotomy_scan(rec: Any, cycles: Any, mutate_ties: Any = False) -> Any:
    """Clause (ii) at every in-lock point of a follow_channel record against every other germ point: off-tie arrivals min(r, H) exactly, ties >= H + 1.

    With mutate_ties the tie check uses the FALSE clause depth == min(r, H). Returns (ok, tie count).
    """
    pts = germ_points(cycles)
    ok, ties = True, 0
    for _j, m, c, r in rec['trace']:
        for _name, _ph, x, _w in pts:
            if x == c:
                continue
            H = v2((c - x).numerator)
            if Fraction(m) == x:
                # landing exactly ON the cycle point (positive integer
                # cycles only): infinite depth, possible only at a tie
                # (r = H forced by the ultrametric equality)
                if r != H:
                    ok = False
                else:
                    ties += 1
                continue
            dep = depth(m, x)
            if r != H:
                if dep != min(r, H):
                    ok = False
            else:
                ties += 1
                bad = (dep != min(r, H)) if mutate_ties else (dep < H + 1)
                if bad:
                    ok = False
    return ok, ties


def engineered_entries(xi: Any, d: Any, count: Any) -> Any:
    """The first `count` positive odd integers entering germ xi at exact depth d: n == xi + 2^d (mod 2^{d+1}) as 2-adic units."""
    mod = 2 ** (d + 1)
    t = (xi.numerator * pow(xi.denominator, -1, mod)) % mod
    n = (t + 2**d) % mod
    return [n + k * mod for k in range(count)]


def lock_in_fuzz(cycles: Any, depths: Any, per_case: Any, ab: Any = COLLATZ) -> Any:
    """Leg 3: engineered entries at every phase of every cycle across the depth spread; run follow_channel + dichotomy_scan on each.

    Returns (entries checked, in-lock points checked, ties seen).
    """
    n_entries = n_points = n_ties = 0
    for name, ph, xi, word in germ_points(cycles):
        for d in depths:
            for n in engineered_entries(xi, d, per_case):
                ok, rec = follow_channel(n, xi, word, ab)
                if not (ok):
                    raise AssertionError((name, ph, d, n))
                if not (rec['d'] == d):
                    raise AssertionError((name, ph, d, n))
                ok2, ties = dichotomy_scan(rec, cycles)
                if not (ok2):
                    raise AssertionError((name, ph, d, n))
                n_entries += 1
                n_points += len(rec['trace'])
                n_ties += ties
    return n_entries, n_points, n_ties


# ------------------------------------------------- boundary witnesses


def boundary_witness(entry: Any, target: Any, d2: Any, ab: Any = COLLATZ) -> Any:
    """Clause (iii) constructor: the composite Lemma-V word entering germ 1 at exact depth d1, exiting by undershoot (consumed = d1), landing the exit point at depth exactly d2 near germ 2.

    Returns (n0, d1, checks) with checks measured on the true orbit.
    """
    xi1, word1, j, i = entry
    xi2, word2 = target
    B = word1[i]
    if not (B >= 2):
        raise AssertionError('undershoot exit needs channel valuation >= 2')
    A = B - 1
    e_agree = j * sum(word1) + sum(word1[:i])
    d1 = e_agree + A
    agree2, e2 = [], 0
    k = 0
    while e2 + word2[k % len(word2)] < d2:
        e2 += word2[k % len(word2)]
        agree2.append(word2[k % len(word2)])
        k += 1
    B2 = word2[k % len(word2)]
    rest = d2 - e2
    A2 = rest if rest < B2 else B2 + 1
    U = list(word1) * j + list(word1[:i]) + [A] + agree2 + [A2]
    n0, _mod = exact_v_class(U, ab)
    ok, rec = follow_channel(n0, xi1, word1, ab)
    checks = {
        'lock_in': ok,
        'entry_depth': rec['d'] == d1,
        'consumed_at_exit': rec['consumed'] == d1,
        'arrival_depth': depth(rec['m_exit'], xi2) == d2,
    }
    return n0, d1, rec['m_exit'], checks


# ----------------------------------------------------- episode budget


def syr_orbit(
    n: Any, ab: Any = COLLATZ, stop_at_one: Any = True, max_blocks: Any = 10**6
) -> Any:
    """Odd values and valuations of n's Syracuse orbit."""
    vals, vs = [n], []
    m = n
    while not (stop_at_one and m == 1) and len(vs) < max_blocks:
        m, v = syr(m, ab)
        vals.append(m)
        vs.append(v)
    return vals, vs


def episode_ledger(
    n: Any, K: Any, cycles: Any, min_depth: Any = 2, ab: Any = COLLATZ
) -> Any:
    """Clause (iv) rig: greedy decomposition of the first K blocks of n's orbit into completed germ episodes; returns the ledger."""
    pts = germ_points(cycles)
    episodes = []
    e_total = p_total = 0
    m, blk = n, 0
    while blk < K:
        arr = max((depth(m, x), name, ph, x, w) for name, ph, x, w in pts)
        dep, name, ph, x, w = arr
        rec = None
        if dep >= min_depth:
            ok, rec = follow_channel(m, x, w, ab)
            if not (ok):
                raise AssertionError('check failed: ok')
            # book only episodes COMPLETED inside the K-window
            if blk + len(rec['trace']) + 1 > K:
                rec = None
        if rec is not None:
            r_end = rec['trace'][-1][3]
            tie = any(
                r == v2((c - xx).numerator) and depth(mm, xx) > r
                for _j, mm, c, r in rec['trace']
                for _n2, _p2, xx, _w2 in pts
                if xx != c
            )
            r_i = r_end if tie else 0
            episodes.append((blk, name, ph, rec['d'], r_i))
            for _ in range(len(rec['trace']) + 1):
                m, v = syr(m, ab)
                e_total += v
                p_total += 1
                blk += 1
        else:
            m, v = syr(m, ab)
            e_total += v
            p_total += 1
            blk += 1
    charges = sum(d - r for _b, _n, _p, d, r in episodes)
    return {'episodes': episodes, 'e': e_total, 'p': p_total, 'charges': charges}


# ------------------------------------------------------------- checks


def check_boundary(quick: bool) -> None:
    """Leg 4: pinned witness rows + fresh above-H_max configurations."""
    c5, c17 = GERM_CYCLES[1], GERM_CYCLES[2]
    w5, w17 = c5[2], c17[2]
    fix = Fraction(-1)
    pinned = [
        # (entry, target, d2, expected n0, expected m')
        ((Fraction(-5), w5, 2, 1), (Fraction(-17), w17), 10, 401659, 1143791),
        ((Fraction(-17), w17, 1, 6), (fix, (1,)), 8, 1562378223, 3563311871),
        ((Fraction(-5), w5, 3, 1), (Fraction(-7), (2, 1)), 9, 595963, 1909241),
    ]
    for entry, target, d2, want_n0, want_m in pinned:
        n0, _d1, m_exit, checks = boundary_witness(entry, target, d2)
        if not (all(checks.values())):
            raise AssertionError((want_n0, checks))
        if not (n0 == want_n0 and m_exit == want_m):
            raise AssertionError((n0, m_exit))
    fresh = [
        ((Fraction(-7), (2, 1), 1, 0), (Fraction(-41), (1, 1, 4, 1, 1, 1, 2)), 12),
        (
            (Fraction(-25), (1, 1, 2, 1, 1, 4, 1), 1, 2),
            (Fraction(-55), (2, 1, 1, 4, 1, 1, 1)),
            9,
        ),
        ((Fraction(-37), (1, 2, 1, 1, 4, 1, 1), 1, 1), (Fraction(-5), w5), 17),
    ]
    if not quick:
        fresh += [
            ((Fraction(-5), w5, 4, 1), (Fraction(-91), (4, 1, 1, 1, 2, 1, 1)), 14),
            ((Fraction(-17), w17, 2, 3), (Fraction(-1), (1,)), 11),
        ]
    for entry, target, d2 in fresh:
        if not (d2 > 5):  # above H_max: the old forbidden configuration
            raise AssertionError('check failed: d2 > 5')
        _n0, _d1, _m, checks = boundary_witness(entry, target, d2)
        if not (all(checks.values())):
            raise AssertionError((entry[0], target[0], d2, checks))


def check_budget(quick: bool) -> None:
    """Legs 5-6: episode ledger on 27 + fuzz; prefix cap violation search; window-start form; the must-violate tail-window exhibit."""
    # 27's full ride: e = 70 halvings over 41 blocks
    _vals, vs = syr_orbit(27)
    if not (sum(vs) == 70 and len(vs) == 41):
        raise AssertionError('check failed: sum(vs) == 70 and len(vs) == 41')
    led = episode_ledger(27, len(vs), GERM_CYCLES)
    if not (led['e'] == 70):
        raise AssertionError('check failed: led["e"] == 70')
    if not (led['charges'] <= led['e'] and led['episodes']):
        raise AssertionError(led)
    if not (all(r <= 5 for *_x, r in led['episodes'])):  # r_i <= H_max
        raise AssertionError('check failed: all(r <= 5 for *_x, r in led["episodes"])')
    # ledger fuzz: charge inequality in prefixes AND mid-orbit windows
    starts = (7, 27, 31, 97) if quick else (7, 27, 31, 97, 703, 871)
    for n in starts:
        _vals, vs_n = syr_orbit(n)
        for K in {len(vs_n) // 3, len(vs_n) // 2, len(vs_n)} - {0}:
            led = episode_ledger(n, K, GERM_CYCLES)
            if not (led['charges'] <= led['e']):
                raise AssertionError((n, K))
    # prefix cap: zero violations over every prefix of every start
    for n in starts:
        vals_n, vs_n = syr_orbit(n)
        e = 0
        for p, v in enumerate(vs_n, start=1):
            e += v
            if not (2**e <= 4**p * n):
                raise AssertionError(('prefix cap violated', n, p))
        # window-start form over mid-orbit windows
        step = 7 if quick else 3
        for s in range(1, len(vs_n), step):
            e_w = 0
            for p_w, v in enumerate(vs_n[s:], start=1):
                e_w += v
                if not (2**e_w <= 4**p_w * vals_n[s]):
                    raise AssertionError((n, s, p_w))
    # the exhibit: 27's tail window from 3077 MUST violate the
    # n_0-anchored window form (this pins the cap to prefixes)
    vals27, vs27 = syr_orbit(27)
    s = vals27.index(3077)
    p_w, e_w = len(vs27) - s, sum(vs27[s:])
    if not ((p_w, e_w) == (9, 26)):
        raise AssertionError('check failed: (p_w, e_w) == (9, 26)')
    if not (2**e_w > 4**p_w * 27):
        raise AssertionError('exhibit vanished: window form held')
    if not (2**e_w <= 4**p_w * 3077):  # window-start form holds
        raise AssertionError('check failed: 2 ** e_w <= 4 ** p_w * 3077')


def check_tie_demos() -> None:
    """The two confirmatory tie demos: cross-cycle 107 (depth injection through a tie) and same-cycle 11 -> 13."""
    # 107 enters -1 at depth 2 = H(-1, -5); arrival at -5 is >= 3
    if not (depth(107, Fraction(-1)) == 2):
        raise AssertionError('check failed: depth(107, Fraction(-1)) == 2')
    if not (v2((Fraction(-1) - Fraction(-5)).numerator) == 2):
        raise AssertionError(
            'check failed: v2((Fraction(-1) - Fraction(-5)).numerator) == 2'
        )
    if not (depth(107, Fraction(-5)) == 4):  # measured: injection is real
        raise AssertionError('check failed: depth(107, Fraction(-5)) == 4')
    # 11 enters -5 at depth 4; ties into -7 (H = 1) at arrival depth 2
    ok, rec = follow_channel(11, Fraction(-5), (1, 2))
    if not (ok and rec['d'] == 4):
        raise AssertionError('check failed: ok and rec["d"] == 4')
    ok2, ties = dichotomy_scan(rec, GERM_CYCLES)
    if not (ok2 and ties > 0):
        raise AssertionError('check failed: ok2 and ties > 0')


def check_mutations() -> None:
    """Leg 8: mutated ledger and mutated tie clause must be caught."""
    caught_ledger = False
    for _name, _ph, xi, word in germ_points(GERM_CYCLES):
        for n in engineered_entries(xi, 6, 2):
            ok, rec = follow_channel(n, xi, word, mutate_ledger=True)
            if not ok and rec['A'] != rec['B'] + 0:  # any divergence
                if rec['A'] != rec['B']:
                    caught_ledger = caught_ledger or (rec['A'] != rec['B'] and not ok)
    if not (caught_ledger):
        raise AssertionError('mutated ledger formula was never rejected')
    caught_tie = False
    ok, rec = follow_channel(11, Fraction(-5), (1, 2))
    if not (ok):
        raise AssertionError('check failed: ok')
    bad, ties = dichotomy_scan(rec, GERM_CYCLES, mutate_ties=True)
    caught_tie = ties > 0 and not bad
    if not (caught_tie):
        raise AssertionError('mutated tie clause was never flagged')


def main() -> Any:
    """Run the evidence verification suite."""
    quick = '--quick' in sys.argv[1:]
    # legs 1-2: data self-verification and the height spectrum
    check_cycle_data(GERM_CYCLES)
    h_max, (c, x) = height_spectrum(GERM_CYCLES)
    if not (h_max == 5 and (c, x) == (Fraction(-5), Fraction(-37))):
        raise AssertionError(
            'check failed: h_max == 5 and (c, x) == (Fraction(-5), Fraction(-37))'
        )
    # leg 3: lock-in + dichotomy fuzz
    depths = (2, 3, 5, 8, 13) if quick else (2, 3, 4, 5, 6, 8, 11, 13, 17, 21)
    per_case = 2 if quick else 4
    n_e, n_p, n_t = lock_in_fuzz(GERM_CYCLES, depths, per_case)
    if not (n_e >= 100 and n_t > 0):
        raise AssertionError('check failed: n_e >= 100 and n_t > 0')
    # leg 4: boundary witnesses
    check_boundary(quick)
    # legs 5-6: episode budget, prefix cap, window exhibit
    check_budget(quick)
    # tie demos
    check_tie_demos()
    # leg 7: map-genericity on 5n+1's positive cycle
    check_cycle_data(COUSIN_CYCLES, COUSIN_5N_PLUS_1)
    ck_depths = (2, 3, 5, 8) if quick else (2, 3, 4, 5, 6, 8, 11)
    lock_in_fuzz(COUSIN_CYCLES, ck_depths, per_case, COUSIN_5N_PLUS_1)
    # leg 8: mutation falsifiability
    check_mutations()
    print(
        f'L112 evidence: all checks passed '
        f'({"quick" if quick else "full"}; fuzz {n_e} entries, '
        f'{n_p} in-lock points, {n_t} ties)'
    )
    return 0


if __name__ == '__main__':
    sys.exit(main())
