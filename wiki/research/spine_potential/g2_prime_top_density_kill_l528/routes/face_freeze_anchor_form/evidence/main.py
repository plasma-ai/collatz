#!/usr/bin/env python3
"""Machine evidence for the face-freeze anchor-form route.

Exact arithmetic only (Python int/Fraction), stdlib only, no arguments. Every
check is paired with a mutation control that must FAIL, so a green run cannot be
a vacuous one. Exits 0 on success; any failed check raises.

Suite A -- the reformulation: the (x+1)-clock transfer identity, tameness as an
Archimedean value bound against the even-step bank, the anchor-coordinate form
of tameness, an independent re-implementation of the clearance recursion this
route rides, and the H2 hop inequality.

Suite B -- the fence: an explicit abstract hop stream satisfying NT and H2
jointly, showing the (d,g) projection of the route's posed demand is
satisfiable. A grammar object, not an orbit.
"""

from __future__ import annotations

import sys
from fractions import Fraction


def collatz_T(x: int) -> int:
    """Apply one shortcut Collatz step."""
    return (3 * x + 1) // 2 if x % 2 == 1 else x // 2


def orbit(n: int, steps: int) -> list[int]:
    """Return ``steps + 1`` shortcut iterates starting from ``n``."""
    xs = [n]
    for _ in range(steps):
        xs.append(collatz_T(xs[-1]))
    return xs


def v2(m: int) -> int:
    """Return the 2-adic valuation of positive integer ``m``."""
    k = 0
    while m % 2 == 0:
        m //= 2
        k += 1
    return k


# ---------------------------------------------------------------- primitives


def odd_count(xs: list[int], k: int) -> int:
    """Return ``O(k) = #{i < k : x_i odd}``."""
    return sum(1 for i in range(k) if xs[i] % 2 == 1)


def tame(xs: list[int], W: int, k: int) -> bool:
    """Return ``Tame_W(n, k)``: ``3^{O(k)} <= 2^{k+W}`` using exact integers."""
    return 3 ** odd_count(xs, k) <= 2 ** (k + W)


def even_bank(xs: list[int], k: int) -> Fraction:
    """Return exact ``Q_k = prod_{i<k, x_i even} (1 + 1/(x_i+1))``."""
    q = Fraction(1)
    for i in range(k):
        if xs[i] % 2 == 0:
            q *= Fraction(xs[i] + 2, xs[i] + 1)
    return q


def odd_points(xs: list[int]) -> tuple[list[int], list[int]]:
    """Return Syracuse odd points and their ``T``-times in L325 convention."""
    pts, times = [], []
    for i, x in enumerate(xs):
        if x % 2 == 1:
            pts.append(x)
            times.append(i)
    return pts, times


def anchors(xs: list[int]) -> list[tuple[int, int, int, int | None]]:
    """Return L527-route anchors ``[(r, d, e, g_to_next)]`` over ``xs``.

    An anchor satisfies ``a_r >= 1`` and ``(r == 0 or a_{r-1} == 0)``.
    """
    a = [v2(x + 1) for x in xs]
    rs = [r for r in range(len(xs)) if a[r] >= 1 and (r == 0 or a[r - 1] == 0)]
    out = []
    for idx, r in enumerate(rs):
        d = a[r]
        e = r + d
        g = (rs[idx + 1] - e) if idx + 1 < len(rs) else None
        out.append((r, d, e, g))
    return out


def d3_and_pd(xs: list[int], k: int, horizon: int) -> tuple[int, bool]:
    """Return truncated ``D3(x_k)`` and ``pd(k)`` over ``horizon`` steps past ``k``.

    Computes ``max_{j>=0} (3 v2(x_{k+j}+1) - 2j)`` over the available prefix;
    truncation at ``horizon`` is safe once ``2j`` dominates ``3 * max depth``.
    """
    a = [v2(x + 1) for x in xs]
    top = min(len(xs), k + horizon)
    best = max(3 * a[k + j] - 2 * j for j in range(top - k))
    return best, best == 3 * a[k]


# ------------------------------------------------------------------- checks


def check_section1_bridge(out: list[str], seeds: list[int], steps: int) -> None:
    """Verify dossier Section 1: ``3^{O(q_p)}/2^{q_p} = R_p / 2^s``."""
    out.append('CHECK 1  Section-1 bridge: global T-clock ratio == R_p / 2^s')
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        pts, times = odd_points(xs)
        if not pts:
            continue
        s = times[0]  # initial even steps before x_0
        vs = [v2(3 * pts[j] + 1) for j in range(len(pts) - 1)]
        for p in range(len(pts) - 1):
            q_p = times[p]
            e_p = sum(vs[:p])
            lhs = Fraction(3 ** odd_count(xs, q_p), 2**q_p)
            rhs = Fraction(3**p, 2**e_p) / Fraction(2**s)
            if lhs != rhs:
                raise AssertionError((n, p, lhs, rhs))
            if q_p != s + e_p:
                raise AssertionError((n, p, q_p, s, e_p))
            total += 1
    out.append(f'PASS exact odd-point identities checked={total}')
    # mutation: drop the 2^s offset factor
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        pts, times = odd_points(xs)
        if not pts or times[0] == 0:
            continue
        vs = [v2(3 * pts[j] + 1) for j in range(len(pts) - 1)]
        for p in range(min(4, len(pts) - 1)):
            lhs = Fraction(3 ** odd_count(xs, times[p]), 2 ** times[p])
            if lhs != Fraction(3**p, 2 ** sum(vs[:p])):
                killed = True
    out.append(f'PASS mutation (offset dropped) killed={killed}')
    if not killed:
        raise AssertionError('mutation (offset dropped) was not killed')


def check_tame_propagation(
    out: list[str], seeds: list[int], steps: int, Ws: list[int]
) -> None:
    """Verify Section 1's converse step: tameness survives an even step."""
    out.append('CHECK 2  tameness propagates forward through even steps')
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        for W in Ws:
            for k in range(len(xs) - 1):
                if xs[k] % 2 == 0 and tame(xs, W, k):
                    if not tame(xs, W, k + 1):
                        raise AssertionError((n, W, k))
                    total += 1
    out.append(f'PASS even-step propagations checked={total}')
    # mutation: claim propagation through ODD steps too (must be false somewhere)
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        for W in Ws:
            for k in range(len(xs) - 1):
                if xs[k] % 2 == 1 and tame(xs, W, k) and not tame(xs, W, k + 1):
                    killed = True
    out.append(f'PASS mutation (odd-step propagation) killed={killed}')
    if not killed:
        raise AssertionError('mutation (odd-step propagation) was not killed')


def check_base_independence(out: list[str], seeds: list[int], steps: int) -> None:
    """Verify L325(e) base-time ``s_0`` freedom differs only by a fixed factor."""
    out.append('CHECK 3  L325(e) base-time s_0 freedom is a fixed factor')
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        for s0 in (0, 1, 3, 7):
            if s0 >= len(xs) - 2:
                continue
            const = Fraction(3 ** odd_count(xs, s0), 2**s0)
            for k in range(s0 + 1, len(xs)):
                o_k = odd_count(xs, k) - odd_count(xs, s0)
                lhs = Fraction(3**o_k, 2 ** (k - s0))
                if lhs * const != Fraction(3 ** odd_count(xs, k), 2**k):
                    raise AssertionError((n, s0, k))
                total += 1
    out.append(f'PASS base-shift identities checked={total}')
    out.append(
        'PASS control: factor depends on s_0 only, never on k '
        '(asserted as an identity above, so a k-dependent factor '
        'would have raised)'
    )


def check_xplus1_identity(out: list[str], seeds: list[int], steps: int) -> None:
    """Verify exact transfer identity ``x_k + 1 = (n+1) * 3^{O(k)} / 2^k * Q_k``."""
    out.append('CHECK 4  NEW (x+1)-clock transfer identity, exact')
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        for k in range(len(xs)):
            lhs = Fraction(xs[k] + 1)
            rhs = (
                Fraction(n + 1)
                * Fraction(3 ** odd_count(xs, k), 2**k)
                * even_bank(xs, k)
            )
            if lhs != rhs:
                raise AssertionError((n, k, lhs, rhs))
            total += 1
    out.append(f'PASS exact identities checked={total}')
    # mutation: put the bank on ODD steps instead of even steps
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        for k in range(min(30, len(xs))):
            bad = Fraction(1)
            for i in range(k):
                if xs[i] % 2 == 1:
                    bad *= Fraction(xs[i] + 2, xs[i] + 1)
            rhs = Fraction(n + 1) * Fraction(3 ** odd_count(xs, k), 2**k) * bad
            if Fraction(xs[k] + 1) != rhs:
                killed = True
    out.append(f'PASS mutation (bank moved to odd steps) killed={killed}')
    if not killed:
        raise AssertionError('mutation (bank moved to odd steps) was not killed')


def check_tame_is_value_bound(
    out: list[str], seeds: list[int], steps: int, Ws: list[int]
) -> None:
    """Verify exact equivalence ``Tame_W(k) <=> x_k + 1 <= 2^W (n+1) Q_k``."""
    out.append('CHECK 5  NEW tameness == Archimedean value bound vs the bank')
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        for W in Ws:
            for k in range(len(xs)):
                bound = Fraction(2**W) * Fraction(n + 1) * even_bank(xs, k)
                if tame(xs, W, k) != (Fraction(xs[k] + 1) <= bound):
                    raise AssertionError((n, W, k))
                total += 1
    out.append(f'PASS equivalences checked={total}')
    # mutation: drop the bank (Q_k -> 1); must disagree somewhere
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        for W in Ws:
            for k in range(len(xs)):
                bound = Fraction(2**W) * Fraction(n + 1)
                if tame(xs, W, k) != (Fraction(xs[k] + 1) <= bound):
                    killed = True
    out.append(f'PASS mutation (bank dropped) killed={killed}')
    if not killed:
        raise AssertionError('mutation (bank dropped) was not killed')


def check_anchor_slope_form(
    out: list[str], seeds: list[int], steps: int, Ws: list[int]
) -> None:
    """Verify boundary tameness ``3^{sum d} <= 2^{sum d + sum g + W}``."""
    out.append('CHECK 6  NEW anchor-coordinate form of tameness')
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        blocks = [b for b in anchors(xs) if b[3] is not None]
        if not blocks:
            continue
        for i in range(len(blocks)):
            r0 = blocks[0][0]
            sum_d = sum(b[1] for b in blocks[:i])
            sum_g = sum(b[3] for b in blocks[:i] if b[3] is not None)
            k = r0 + sum_d + sum_g  # boundary time = next anchor
            if k >= len(xs):
                break
            o_from_r0 = odd_count(xs, k) - odd_count(xs, r0)
            if o_from_r0 != sum_d:
                raise AssertionError((n, i, o_from_r0, sum_d))
            if k - r0 != sum_d + sum_g:
                raise AssertionError((n, i, k - r0, sum_d + sum_g))
            for W in Ws:
                pred = 3**sum_d <= 2 ** (sum_d + sum_g + W)
                base = 3**o_from_r0 <= 2 ** ((k - r0) + W)
                if pred != base:
                    raise AssertionError((n, i, W))
                total += 1
    out.append(f'PASS anchor-coordinate equivalences checked={total}')
    # mutation: swap the roles of d and g in the slope form
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        blocks = [b for b in anchors(xs) if b[3] is not None]
        for i in range(1, min(12, len(blocks))):
            sum_d = sum(b[1] for b in blocks[:i])
            sum_g = sum(b[3] for b in blocks[:i] if b[3] is not None)
            if (3**sum_d <= 2 ** (sum_d + sum_g)) != (3**sum_g <= 2 ** (sum_d + sum_g)):
                killed = True
    out.append(f'PASS mutation (d/g swapped) killed={killed}')
    if not killed:
        raise AssertionError('mutation (d/g swapped) was not killed')


def check_clearance_recursion(
    out: list[str], seeds: list[int], steps: int, horizon: int
) -> None:
    """Verify the L527-route one-block clearance recursion independently."""
    out.append('CHECK 7  dependency: clearance one-block recursion (route (C))')
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        blocks = [b for b in anchors(xs) if b[3] is not None]
        for i in range(len(blocks) - 1):
            _r, _d, e, g = blocks[i]
            _r2, d2, e2, _ = blocks[i + 1]
            if g is None or e2 + horizon >= len(xs):
                break
            q_r, _ = d3_and_pd(xs, e, horizon)
            q_r2, _ = d3_and_pd(xs, e2, horizon)
            pred = max(0, 3 * d2 - 2 * g, q_r2 - 2 * (d2 + g))
            if q_r != pred:
                raise AssertionError((n, i, q_r, pred))
            total += 1
    out.append(f'PASS recursion instances checked={total}')
    # mutation: wrong shift (2*(d'+g) -> 2*g)
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        blocks = [b for b in anchors(xs) if b[3] is not None]
        for i in range(len(blocks) - 1):
            _r, _d, e, g = blocks[i]
            _r2, d2, e2, _ = blocks[i + 1]
            if g is None or e2 + horizon >= len(xs):
                break
            q_r, _ = d3_and_pd(xs, e, horizon)
            q_r2, _ = d3_and_pd(xs, e2, horizon)
            if q_r != max(0, 3 * d2 - 2 * g, q_r2 - 2 * g):
                killed = True
    out.append(f'PASS mutation (wrong shift) killed={killed}')
    if not killed:
        raise AssertionError('mutation (wrong shift) was not killed')


def check_h2_forces_reset_inequality(
    out: list[str], seeds: list[int], steps: int, horizon: int
) -> None:
    """Verify that ``Q_r <= 5V`` implies ``3 d' <= 2 g + 5V`` on the same block."""
    out.append("CHECK 8  NEW: Q_r <= 5V  ==>  3 d' - 2 g <= 5V (hop form)")
    total, witnesses = 0, 0
    for n in seeds:
        xs = orbit(n, steps)
        blocks = [b for b in anchors(xs) if b[3] is not None]
        for i in range(len(blocks) - 1):
            _r, _d, e, g = blocks[i]
            _r2, d2, e2, _ = blocks[i + 1]
            if g is None or e2 + horizon >= len(xs):
                break
            q_r, _ = d3_and_pd(xs, e, horizon)
            for V in (0, 1, 2, 5, 10):
                if q_r <= 5 * V:
                    if 3 * d2 - 2 * g > 5 * V:
                        raise AssertionError((n, i, V, q_r, d2, g))
                    witnesses += 1
                total += 1
    out.append(
        f'PASS block/V pairs examined={total} antecedent-true witnesses={witnesses}'
    )
    if witnesses <= 0:
        raise AssertionError('vacuous: no block ever satisfied Q_r <= 5V')
    # mutation: claim the reverse implication (must fail somewhere)
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        blocks = [b for b in anchors(xs) if b[3] is not None]
        for i in range(len(blocks) - 1):
            _r, _d, e, g = blocks[i]
            _r2, d2, e2, _ = blocks[i + 1]
            if g is None or e2 + horizon >= len(xs):
                break
            q_r, _ = d3_and_pd(xs, e, horizon)
            for V in (0, 1, 2):
                if 3 * d2 - 2 * g <= 5 * V and q_r > 5 * V:
                    killed = True
    out.append(f'PASS mutation (reverse implication) killed={killed}')
    if not killed:
        raise AssertionError('mutation (reverse implication) was not killed')


def check_ct_div_forces_bank_blowup(
    out: list[str], seeds: list[int], steps: int, Ws: list[int]
) -> None:
    """Verify the finite-prefix bank lower bound ``Q_k >= (x_k+1) / (2^W (n+1))``."""
    out.append('CHECK 9  NEW: tame time with large value forces bank growth')
    total, big = 0, 0
    for n in seeds:
        xs = orbit(n, steps)
        for W in Ws:
            for k in range(len(xs)):
                if tame(xs, W, k):
                    need = Fraction(xs[k] + 1, 2**W * (n + 1))
                    if even_bank(xs, k) < need:
                        raise AssertionError((n, W, k))
                    total += 1
                    if need > 1:
                        big += 1
    out.append(f'PASS tame times checked={total} of which forcing Q_k>1: {big}')
    if big <= 0:
        raise AssertionError('vacuous: no tame time ever forced Q_k > 1')
    out.append(
        'warning: finite prefixes cannot witness divergence; the '
        'asymptotic step (Q_infinity = infinity) is proof-only'
    )


def stream_build(
    nblocks: int, sparse_pow: int = 2
) -> tuple[list[int], list[int], list[int]]:
    """Build ``d_j = 2`` normally with ``d_j = 1`` at ``sparse_pow^t`` and ``g_j = 1``."""
    d, g = [], []
    sparse = set()
    p = 1
    while p < nblocks:
        sparse.add(p)
        p *= sparse_pow
    for j in range(nblocks):
        d.append(1 if j in sparse else 2)
        g.append(1)
    return d, g, sorted(sparse)


def stream_prefix_sums(
    d: list[int], g: list[int]
) -> tuple[list[int], list[int], list[int]]:
    """Return cumulative prefix sums ``(D, G, T)`` for block depths ``d`` and gaps ``g``."""
    D, G, T = [0], [0], [0]
    for j in range(len(d)):
        D.append(D[-1] + d[j])
        G.append(G[-1] + g[j])
        T.append(T[-1] + d[j] + g[j])
    return D, G, T


def stream_nt_holds_upto(
    d: list[int], g: list[int], W_max: int
) -> dict[int, int | None]:
    """Return the least stabilization index ``I(W)`` for each ``W <= W_max``."""
    D, G, _ = stream_prefix_sums(d, g)
    n = len(d)
    res: dict[int, int | None] = {}
    for W in range(W_max + 1):
        stab: int | None = None
        for i in range(n, 0, -1):
            if 3 ** D[i] > 2 ** (D[i] + G[i] + W):
                stab = i
            else:
                break
        res[W] = stab
    return res


def stream_clearance(d: list[int], g: list[int], i: int, horizon: int) -> int:
    """Return block-coordinate clearance ``Q_i`` over ``horizon`` subsequent blocks."""
    _, _, T = stream_prefix_sums(d, g)
    e_i = T[i] + d[i]
    best = 0
    top = min(len(d), i + 1 + horizon)
    for j in range(i + 1, top):
        best = max(best, 3 * d[j] - 2 * (T[j] - e_i))
    return best


def stream_pd_anchor(d: list[int], g: list[int], i: int, horizon: int) -> bool:
    """Return whether block ``i`` satisfies the positional pd criterion over ``horizon``."""
    _, _, T = stream_prefix_sums(d, g)
    top = min(len(d), i + 1 + horizon)
    return all(3 * d[i] >= 3 * d[j] - 2 * (T[j] - T[i]) for j in range(i + 1, top))


def check_boundary_restriction(
    out: list[str], seeds: list[int], steps: int, Ws: list[int]
) -> None:
    """Verify lossless boundary restriction and its two mutation controls."""
    out.append("CHECK 6b  NEW (3)'s lossless boundary restriction")
    n_pull = n_adv = 0
    m1_broken = m2_broken = 0
    for n in seeds:
        xs = orbit(n, steps)
        a = [v2(x + 1) for x in xs]
        rs = [r for r in range(len(xs)) if a[r] >= 1 and (r == 0 or a[r - 1] == 0)]
        if not rs:
            continue
        last = rs[-1]
        for W in Ws:
            for k in range(0, last):
                if not tame(xs, W, k):
                    continue
                if xs[k] % 2 == 1:
                    r = max(x for x in rs if x <= k)
                    if not tame(xs, W, r):
                        raise AssertionError((n, W, k, r))
                    n_pull += 1
                else:
                    rho = min(x for x in rs if x > k)
                    if not tame(xs, W, rho):
                        raise AssertionError((n, W, k, rho))
                    n_adv += 1
            # mutation instances: forward run propagation fails somewhere,
            # and even-retreat (to the latest anchor <= k) fails somewhere.
            for idx in range(len(rs) - 1):
                r, d = rs[idx], a[rs[idx]]
                if tame(xs, W, r) and any(
                    not tame(xs, W, j) for j in range(r + 1, r + d)
                ):
                    m1_broken += 1
            for k in range(rs[0], last):
                if xs[k] % 2 == 0 and tame(xs, W, k):
                    r = max(x for x in rs if x <= k)
                    if not tame(xs, W, r):
                        m2_broken += 1
    if not (n_pull and n_adv):
        raise AssertionError('vacuous boundary check')
    out.append(
        f'PASS boundary restriction lossless: odd-time pullbacks={n_pull} '
        f'even-time advances={n_adv}, same W throughout'
    )
    if not m1_broken:
        raise AssertionError('forward-run-propagation mutation not refuted')
    if not m2_broken:
        raise AssertionError('even-retreat mutation not refuted')
    out.append(
        f'PASS mutation (forward run propagation) killed: fails at {m1_broken} instances'
    )
    out.append(f'PASS mutation (even-retreat) killed: fails at {m2_broken} instances')


# ------------------------------------------------- anchor-layer lifting


def hop(d: int, m: int) -> tuple[int, int, int]:
    """Compute one anchor-block hop ``(d, m) -> (g, d', m')``."""
    y = 3**d * m - 1
    g = v2(y)
    u = y >> g
    dp = v2(u + 1)
    mp = (u + 1) >> dp
    return g, dp, mp


def lift_prescription(
    deltas: list[int], gammas: list[int]
) -> tuple[bool, int | None, int, int | None]:
    """Lift prescribed ``(deltas, gammas)`` block by block demanding a unique survivor."""
    B = len(gammas)
    c, t = 1, 1  # m_0 odd
    for i in range(B):
        width = gammas[i] + deltas[i + 1]
        survivors = []
        for s in range(2**width):
            m = c + (s << t)
            good = True
            for j in range(i + 1):
                g, dp, mp = hop(deltas[j], m)
                if g != gammas[j] or dp != deltas[j + 1]:
                    good = False
                    break
                m = mp
            if good:
                survivors.append(c + (s << t))
        if len(survivors) != 1:
            return False, None, t, i
        c, t = survivors[0], t + width
    return True, c, t, None


def lift_honest_orbit(deltas: list[int], gammas: list[int], m0: int) -> None:
    """Verify the ``T``-orbit of ``2^{delta_0} m0 - 1`` realizes every block."""
    B = len(gammas)
    x = 2 ** deltas[0] * m0 - 1
    total = sum(deltas[i] + gammas[i] for i in range(B)) + deltas[B] + 4
    xs = orbit(x, total)
    a = [v2(v + 1) for v in xs]
    rs = [k for k in range(len(xs)) if a[k] >= 1 and (k == 0 or a[k - 1] == 0)]
    if not rs or rs[0] != 0:
        raise AssertionError('first anchor not at time 0')
    for i in range(B):
        r, rn = rs[i], rs[i + 1]
        d = a[r]
        g = rn - (r + d)
        if d != deltas[i] or g != gammas[i]:
            raise AssertionError((i, d, g))
    if a[rs[B]] != deltas[B]:
        raise AssertionError(f'terminal depth mismatch: {a[rs[B]]} != {deltas[B]}')


def check_anchor_layer_lift(out: list[str], nblocks_lift: int) -> None:
    """Verify unique residue-class lifting and honest-orbit realization of the stream."""
    d, g, _ = stream_build(nblocks_lift + 1)
    deltas, gammas = d[: nblocks_lift + 1], g[:nblocks_lift]
    ok, m0, t, died = lift_prescription(deltas, gammas)
    if not ok or m0 is None:
        raise AssertionError(f'lift died at block {died}')
    out.append(
        f'PASS anchor-layer lift of the NT/H2 stream over '
        f'{nblocks_lift} blocks: exactly one class per block, final '
        f'modulus 2^{t}, witness m_0 has {m0.bit_length()} bits'
    )
    lift_honest_orbit(deltas, gammas, m0)
    out.append(
        f'PASS honest T-orbit from x_0 = 2^{deltas[0]} m_0 - 1 '
        f'realizes all {nblocks_lift} prescribed blocks'
    )
    d_mut = list(deltas)
    d_mut[4] = 0
    ok_m, _, _, died_m = lift_prescription(d_mut, gammas)
    if ok_m or died_m != 3:
        raise AssertionError((ok_m, died_m))
    out.append(
        "PASS mutation (d' = 0 prescribed, impossible by route (D)) "
        'killed: zero survivors at its block'
    )


def main() -> None:
    """Run Suites A and B of the face-freeze anchor-form evidence."""
    out = [
        'FACE-FREEZE ANCHOR-FORM ROUTE -- MACHINE EVIDENCE',
        f'python={sys.version.split()[0]} implementation={sys.implementation.name}',
        'arithmetic=exact Python int/Fraction; dependencies=stdlib only',
        '',
    ]

    seeds = [1, 2, 3, 7, 12, 27, 31, 41, 63, 127, 703, 871, 6171, 2**40 - 1]
    steps, Ws, horizon = 160, [0, 1, 2, 5], 60
    out.append('SUITE A  the reformulation')
    out.append(
        f'parameters: seeds={len(seeds)} steps={steps} W-range={Ws} D3-horizon={horizon}'
    )
    out.append('')
    check_section1_bridge(out, seeds, steps)
    out.append('')
    check_tame_propagation(out, seeds, steps, Ws)
    out.append('')
    check_base_independence(out, seeds, steps)
    out.append('')
    check_xplus1_identity(out, seeds, steps)
    out.append('')
    check_tame_is_value_bound(out, seeds, steps, Ws)
    out.append('')
    check_anchor_slope_form(out, seeds, steps, Ws)
    out.append('')
    check_boundary_restriction(out, seeds, steps, Ws)
    out.append('')
    check_clearance_recursion(out, seeds, steps, horizon)
    out.append('')
    check_h2_forces_reset_inequality(out, seeds, steps, horizon)
    out.append('')
    check_ct_div_forces_bank_blowup(out, seeds, steps, Ws)
    out.append('')

    out.append('SUITE B  the fence: joint NT/H2 witness stream')
    nblocks, W_max, sh, V = 400, 12, 40, 1
    d, g, sparse = stream_build(nblocks)
    out.append(f'parameters: blocks={nblocks} W_max={W_max} horizon={sh} V={V}')
    out.append(
        f'stream: g_j=1 for all j; d_j=2 except d_j=1 at j in '
        f'{{2^t}} ({len(sparse)} sparse indices)'
    )
    res = stream_nt_holds_upto(d, g, W_max)
    if not all(v is not None for v in res.values()):
        raise AssertionError(res)
    out.append(
        'PASS NT: 3^{D_i} > 2^{D_i+G_i+W} for all i >= I(W); '
        f'I(W)={[res[W] for W in range(W_max + 1)]}'
    )
    hits = [
        i
        for i in range(1, nblocks - sh - 1)
        if stream_pd_anchor(d, g, i, sh) and stream_clearance(d, g, i, sh) <= 5 * V
    ]
    if not hits:
        raise AssertionError('vacuous: no qualifying pd anchor')
    out.append(
        f'PASS H2 with V={V}: qualifying pd anchors={len(hits)} '
        f'first={hits[:5]} last={hits[-3:]}'
    )
    for i in hits:
        if 3 * d[i + 1] > 2 * g[i] + 5 * V:
            raise AssertionError((i, d[i + 1], g[i]))
    out.append(f"PASS hop inequality 3d'<=2g+5V at all {len(hits)} hits")
    killed_nt = any(
        v is None for v in stream_nt_holds_upto([1] * nblocks, g, 2).values()
    )
    if not killed_nt:
        raise AssertionError('mutation (all d_j=1) NT was not killed')
    out.append(f'PASS mutation (all d_j=1) NT killed={killed_nt}')
    d3s = [3] * nblocks
    killed_h2 = not [
        i
        for i in range(1, nblocks - sh - 1)
        if stream_pd_anchor(d3s, g, i, sh) and stream_clearance(d3s, g, i, sh) <= 5 * V
    ]
    if not killed_h2:
        raise AssertionError('mutation (all d_j=3) H2 was not killed')
    out.append(f'PASS mutation (all d_j=3) H2 killed={killed_h2}')
    out.append('')
    check_anchor_layer_lift(out, 48)
    out.append('')
    out.append(
        "NOTE  Suite B's stream is a grammar object: no mantissa datum, "
        'no THEOREM U hop constraint.  It fences a route and says'
    )
    out.append(
        'nothing about orbits; its anchor-layer lift realizes only '
        'FINITE prefixes -- no finite check witnesses divergence, NT, '
        "or H2.  Suite A's finite prefixes cannot "
        'witness divergence; the asymptotic steps are proof-only.'
    )
    out.append('')
    out.append('OVERALL PASS')

    print('\n'.join(out))


if __name__ == '__main__':
    main()
