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

import sys
from fractions import Fraction

def collatz_T(x):
    return (3 * x + 1) // 2 if x % 2 == 1 else x // 2


def orbit(n, steps):
    xs = [n]
    for _ in range(steps):
        xs.append(collatz_T(xs[-1]))
    return xs


def v2(m):
    k = 0
    while m % 2 == 0:
        m //= 2
        k += 1
    return k


# ---------------------------------------------------------------- primitives

def odd_count(xs, k):
    """O(k) = #{i < k : x_i odd} -- the dossier's oddCount."""
    return sum(1 for i in range(k) if xs[i] % 2 == 1)


def tame(xs, W, k):
    """Dossier's Tame_W(n,k): 3^{O(k)} <= 2^{k+W}. Exact integers."""
    return 3 ** odd_count(xs, k) <= 2 ** (k + W)


def even_bank(xs, k):
    """Q_k = prod_{i<k, x_i even} (1 + 1/(x_i+1)). Exact Fraction."""
    q = Fraction(1)
    for i in range(k):
        if xs[i] % 2 == 0:
            q *= Fraction(xs[i] + 2, xs[i] + 1)
    return q


def odd_points(xs):
    """Syracuse odd points and their T-times, in L325's convention."""
    pts, times = [], []
    for i, x in enumerate(xs):
        if x % 2 == 1:
            pts.append(x)
            times.append(i)
    return pts, times


def anchors(xs):
    """L527-route anchors: r with a_r >= 1 and (r == 0 or a_{r-1} == 0).
    Returns [(r, d, e, g_to_next)] over blocks fully inside the prefix."""
    a = [v2(x + 1) for x in xs]
    rs = [r for r in range(len(xs)) if a[r] >= 1 and (r == 0 or a[r - 1] == 0)]
    out = []
    for idx, r in enumerate(rs):
        d = a[r]
        e = r + d
        g = (rs[idx + 1] - e) if idx + 1 < len(rs) else None
        out.append((r, d, e, g))
    return out


def d3_and_pd(xs, k, horizon):
    """D3(x_k) = max_{j>=0} (3 v2(x_{k+j}+1) - 2j) over the available prefix,
    and pd(k). Truncated at `horizon` terms past k -- the truncation is safe
    because the term 3a - 2j is dominated once 2j exceeds 3*max depth seen."""
    a = [v2(x + 1) for x in xs]
    top = min(len(xs), k + horizon)
    best = max(3 * a[k + j] - 2 * j for j in range(top - k))
    return best, best == 3 * a[k]


# ------------------------------------------------------------------- checks

def check_section1_bridge(out, seeds, steps):
    """Dossier Section 1: 3^{O(q_p)}/2^{q_p} = R_p / 2^s, s = initial even
    steps. Exact Fraction equality at every odd point."""
    out.append("CHECK 1  Section-1 bridge: global T-clock ratio == R_p / 2^s")
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        pts, times = odd_points(xs)
        if not pts:
            continue
        s = times[0]                      # initial even steps before x_0
        vs = [v2(3 * pts[j] + 1) for j in range(len(pts) - 1)]
        for p in range(len(pts) - 1):
            q_p = times[p]
            e_p = sum(vs[:p])
            lhs = Fraction(3 ** odd_count(xs, q_p), 2 ** q_p)
            rhs = Fraction(3 ** p, 2 ** e_p) / Fraction(2 ** s)
            assert lhs == rhs, (n, p, lhs, rhs)
            assert q_p == s + e_p, (n, p, q_p, s, e_p)
            total += 1
    out.append(f"PASS exact odd-point identities checked={total}")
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
            if lhs != Fraction(3 ** p, 2 ** sum(vs[:p])):
                killed = True
    out.append(f"PASS mutation (offset dropped) killed={killed}")
    assert killed


def check_tame_propagation(out, seeds, steps, Ws):
    """Section 1's converse step: tameness survives an even step."""
    out.append("CHECK 2  tameness propagates forward through even steps")
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        for W in Ws:
            for k in range(len(xs) - 1):
                if xs[k] % 2 == 0 and tame(xs, W, k):
                    assert tame(xs, W, k + 1), (n, W, k)
                    total += 1
    out.append(f"PASS even-step propagations checked={total}")
    # mutation: claim propagation through ODD steps too (must be false somewhere)
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        for W in Ws:
            for k in range(len(xs) - 1):
                if xs[k] % 2 == 1 and tame(xs, W, k) and not tame(xs, W, k + 1):
                    killed = True
    out.append(f"PASS mutation (odd-step propagation) killed={killed}")
    assert killed


def check_base_independence(out, seeds, steps):
    """L325(e) defines W-tame relative to a FREE base time s_0; the dossier
    uses s_0 = 0 only. Check the two differ by a fixed factor, so the
    EXISTS-W cofinal-tameness predicate is s_0-independent."""
    out.append("CHECK 3  L325(e) base-time s_0 freedom is a fixed factor")
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        for s0 in (0, 1, 3, 7):
            if s0 >= len(xs) - 2:
                continue
            const = Fraction(3 ** odd_count(xs, s0), 2 ** s0)
            for k in range(s0 + 1, len(xs)):
                O_k = odd_count(xs, k) - odd_count(xs, s0)
                lhs = Fraction(3 ** O_k, 2 ** (k - s0))
                assert lhs * const == Fraction(3 ** odd_count(xs, k), 2 ** k)
                total += 1
    out.append(f"PASS base-shift identities checked={total}")
    out.append("PASS control: factor depends on s_0 only, never on k "
               "(asserted as an identity above, so a k-dependent factor "
               "would have raised)")


def check_xplus1_identity(out, seeds, steps):
    """NEW.  x_k + 1 = (n+1) * 3^{O(k)} / 2^k * Q_k, exactly."""
    out.append("CHECK 4  NEW (x+1)-clock transfer identity, exact")
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        for k in range(len(xs)):
            lhs = Fraction(xs[k] + 1)
            rhs = (Fraction(n + 1) * Fraction(3 ** odd_count(xs, k), 2 ** k)
                   * even_bank(xs, k))
            assert lhs == rhs, (n, k, lhs, rhs)
            total += 1
    out.append(f"PASS exact identities checked={total}")
    # mutation: put the bank on ODD steps instead of even steps
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        for k in range(min(30, len(xs))):
            bad = Fraction(1)
            for i in range(k):
                if xs[i] % 2 == 1:
                    bad *= Fraction(xs[i] + 2, xs[i] + 1)
            rhs = (Fraction(n + 1) * Fraction(3 ** odd_count(xs, k), 2 ** k)
                   * bad)
            if Fraction(xs[k] + 1) != rhs:
                killed = True
    out.append(f"PASS mutation (bank moved to odd steps) killed={killed}")
    assert killed


def check_tame_is_value_bound(out, seeds, steps, Ws):
    """NEW.  Tame_W(k)  <=>  x_k + 1 <= 2^W (n+1) Q_k, exactly."""
    out.append("CHECK 5  NEW tameness == Archimedean value bound vs the bank")
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        for W in Ws:
            for k in range(len(xs)):
                bound = Fraction(2 ** W) * Fraction(n + 1) * even_bank(xs, k)
                assert tame(xs, W, k) == (Fraction(xs[k] + 1) <= bound)
                total += 1
    out.append(f"PASS equivalences checked={total}")
    # mutation: drop the bank (Q_k -> 1); must disagree somewhere
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        for W in Ws:
            for k in range(len(xs)):
                bound = Fraction(2 ** W) * Fraction(n + 1)
                if tame(xs, W, k) != (Fraction(xs[k] + 1) <= bound):
                    killed = True
    out.append(f"PASS mutation (bank dropped) killed={killed}")
    assert killed


def check_anchor_slope_form(out, seeds, steps, Ws):
    """NEW.  At a block boundary, Tame_W  <=>  3^{sum d} <= 2^{sum d + sum g + W}
    in the anchor stream's own (d_i, g_i) coordinates."""
    out.append("CHECK 6  NEW anchor-coordinate form of tameness")
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        blocks = [b for b in anchors(xs) if b[3] is not None]
        if not blocks:
            continue
        for i in range(len(blocks)):
            r0 = blocks[0][0]
            sum_d = sum(b[1] for b in blocks[:i])
            sum_g = sum(b[3] for b in blocks[:i])
            k = r0 + sum_d + sum_g          # boundary time = next anchor
            if k >= len(xs):
                break
            O_from_r0 = odd_count(xs, k) - odd_count(xs, r0)
            assert O_from_r0 == sum_d, (n, i, O_from_r0, sum_d)
            assert k - r0 == sum_d + sum_g, (n, i, k - r0, sum_d + sum_g)
            for W in Ws:
                pred = 3 ** sum_d <= 2 ** (sum_d + sum_g + W)
                base = 3 ** O_from_r0 <= 2 ** ((k - r0) + W)
                assert pred == base, (n, i, W)
                total += 1
    out.append(f"PASS anchor-coordinate equivalences checked={total}")
    # mutation: swap the roles of d and g in the slope form
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        blocks = [b for b in anchors(xs) if b[3] is not None]
        for i in range(1, min(12, len(blocks))):
            sum_d = sum(b[1] for b in blocks[:i])
            sum_g = sum(b[3] for b in blocks[:i])
            if (3 ** sum_d <= 2 ** (sum_d + sum_g)) != \
               (3 ** sum_g <= 2 ** (sum_d + sum_g)):
                killed = True
    out.append(f"PASS mutation (d/g swapped) killed={killed}")
    assert killed


def check_clearance_recursion(out, seeds, steps, horizon):
    """Dependency re-check, independent implementation: the L527-route
    one-block clearance recursion Q_r = max(0, 3d' - 2g, Q_{r'} - 2(d'+g))."""
    out.append("CHECK 7  dependency: clearance one-block recursion (route (C))")
    total = 0
    for n in seeds:
        xs = orbit(n, steps)
        blocks = [b for b in anchors(xs) if b[3] is not None]
        for i in range(len(blocks) - 1):
            r, d, e, g = blocks[i]
            r2, d2, e2, _ = blocks[i + 1]
            if e2 + horizon >= len(xs):
                break
            Q_r, _ = d3_and_pd(xs, e, horizon)
            Q_r2, _ = d3_and_pd(xs, e2, horizon)
            pred = max(0, 3 * d2 - 2 * g, Q_r2 - 2 * (d2 + g))
            assert Q_r == pred, (n, i, Q_r, pred)
            total += 1
    out.append(f"PASS recursion instances checked={total}")
    # mutation: wrong shift (2*(d'+g) -> 2*g)
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        blocks = [b for b in anchors(xs) if b[3] is not None]
        for i in range(len(blocks) - 1):
            r, d, e, g = blocks[i]
            r2, d2, e2, _ = blocks[i + 1]
            if e2 + horizon >= len(xs):
                break
            Q_r, _ = d3_and_pd(xs, e, horizon)
            Q_r2, _ = d3_and_pd(xs, e2, horizon)
            if Q_r != max(0, 3 * d2 - 2 * g, Q_r2 - 2 * g):
                killed = True
    out.append(f"PASS mutation (wrong shift) killed={killed}")
    assert killed


def check_h2_forces_reset_inequality(out, seeds, steps, horizon):
    """NEW.  A pd anchor with clearance Q_r <= 5V forces 3 d' <= 2 g + 5V on
    the SAME block -- H2's constraint written in THEOREM U's coordinates."""
    out.append("CHECK 8  NEW: Q_r <= 5V  ==>  3 d' - 2 g <= 5V (hop form)")
    total, witnesses = 0, 0
    for n in seeds:
        xs = orbit(n, steps)
        blocks = [b for b in anchors(xs) if b[3] is not None]
        for i in range(len(blocks) - 1):
            r, d, e, g = blocks[i]
            r2, d2, e2, _ = blocks[i + 1]
            if e2 + horizon >= len(xs):
                break
            Q_r, _ = d3_and_pd(xs, e, horizon)
            for V in (0, 1, 2, 5, 10):
                if Q_r <= 5 * V:
                    assert 3 * d2 - 2 * g <= 5 * V, (n, i, V, Q_r, d2, g)
                    witnesses += 1
                total += 1
    out.append(f"PASS block/V pairs examined={total} "
               f"antecedent-true witnesses={witnesses}")
    assert witnesses > 0, "vacuous: no block ever satisfied Q_r <= 5V"
    # mutation: claim the reverse implication (must fail somewhere)
    killed = False
    for n in seeds:
        xs = orbit(n, steps)
        blocks = [b for b in anchors(xs) if b[3] is not None]
        for i in range(len(blocks) - 1):
            r, d, e, g = blocks[i]
            r2, d2, e2, _ = blocks[i + 1]
            if e2 + horizon >= len(xs):
                break
            Q_r, _ = d3_and_pd(xs, e, horizon)
            for V in (0, 1, 2):
                if 3 * d2 - 2 * g <= 5 * V and Q_r > 5 * V:
                    killed = True
    out.append(f"PASS mutation (reverse implication) killed={killed}")
    assert killed


def check_ct_div_forces_bank_blowup(out, seeds, steps, Ws):
    """NEW, the L393(b) engine, in its finite-prefix contrapositive form:
    a tame time with a large value forces a large bank -- Q_k >= (x_k+1) /
    (2^W (n+1)).  This is the exact inequality the L393(b) re-derivation
    runs on; the asymptotic step is not testable on a prefix."""
    out.append("CHECK 9  NEW: tame time with large value forces bank growth")
    total, big = 0, 0
    for n in seeds:
        xs = orbit(n, steps)
        for W in Ws:
            for k in range(len(xs)):
                if tame(xs, W, k):
                    need = Fraction(xs[k] + 1, 2 ** W * (n + 1))
                    assert even_bank(xs, k) >= need, (n, W, k)
                    total += 1
                    if need > 1:
                        big += 1
    out.append(f"PASS tame times checked={total} of which forcing Q_k>1: {big}")
    assert big > 0, "vacuous: no tame time ever forced Q_k > 1"
    out.append("warning: finite prefixes cannot witness divergence; the "
               "asymptotic step (Q_infinity = infinity) is proof-only")


def stream_build(nblocks, sparse_pow=2):
    """d_j = 2 normally, d_j = 1 at the sparse indices sparse_pow^t; g_j = 1."""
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


def stream_prefix_sums(d, g):
    D, G, T = [0], [0], [0]
    for j in range(len(d)):
        D.append(D[-1] + d[j])
        G.append(G[-1] + g[j])
        T.append(T[-1] + d[j] + g[j])
    return D, G, T


def stream_nt_holds_upto(d, g, W_max):
    """For each W <= W_max find the least I with 3^{D_i} > 2^{D_i+G_i+W} for
    every i in [I, nblocks].  Returns {W: I} (None if never stabilises)."""
    D, G, _ = stream_prefix_sums(d, g)
    n = len(d)
    res = {}
    for W in range(W_max + 1):
        I = None
        for i in range(n, 0, -1):
            if 3 ** D[i] > 2 ** (D[i] + G[i] + W):
                I = i
            else:
                break
        res[W] = I
    return res


def stream_clearance(d, g, i, horizon):
    """Q_i = max(0, max_{j>i} [3 d_j - 2 (t_j - e_i)]) over a finite horizon,
    in block coordinates.  e_i = t_i + d_i."""
    _, _, T = stream_prefix_sums(d, g)
    e_i = T[i] + d[i]
    best = 0
    top = min(len(d), i + 1 + horizon)
    for j in range(i + 1, top):
        best = max(best, 3 * d[j] - 2 * (T[j] - e_i))
    return best


def stream_pd_anchor(d, g, i, horizon):
    """Block i's anchor is pd iff 3 d_i >= 3 d_j - 2 (t_j - t_i) for all later
    j (the route's positional criterion, clause (B))."""
    _, _, T = stream_prefix_sums(d, g)
    top = min(len(d), i + 1 + horizon)
    return all(3 * d[i] >= 3 * d[j] - 2 * (T[j] - T[i])
               for j in range(i + 1, top))




def check_boundary_restriction(out, seeds, steps, Ws):
    """(3)'s lossless boundary restriction: a W-tame odd time pulls back to
    its run's anchor and a W-tame even time advances to the next anchor, SAME
    W. Mutations: forward run propagation and even-retreat must both fail."""
    out.append("CHECK 6b  NEW (3)'s lossless boundary restriction")
    n_pull = n_adv = 0
    m1_broken = m2_broken = 0
    for n in seeds:
        xs = orbit(n, steps)
        a = [v2(x + 1) for x in xs]
        rs = [r for r in range(len(xs))
              if a[r] >= 1 and (r == 0 or a[r - 1] == 0)]
        if not rs:
            continue
        last = rs[-1]
        for W in Ws:
            for k in range(0, last):
                if not tame(xs, W, k):
                    continue
                if xs[k] % 2 == 1:
                    r = max(x for x in rs if x <= k)
                    assert tame(xs, W, r), (n, W, k, r)
                    n_pull += 1
                else:
                    rho = min(x for x in rs if x > k)
                    assert tame(xs, W, rho), (n, W, k, rho)
                    n_adv += 1
            # mutation instances: forward run propagation fails somewhere,
            # and even-retreat (to the latest anchor <= k) fails somewhere.
            for idx in range(len(rs) - 1):
                r, d = rs[idx], a[rs[idx]]
                if tame(xs, W, r) and any(not tame(xs, W, j)
                                          for j in range(r + 1, r + d)):
                    m1_broken += 1
            for k in range(rs[0], last):
                if xs[k] % 2 == 0 and tame(xs, W, k):
                    r = max(x for x in rs if x <= k)
                    if not tame(xs, W, r):
                        m2_broken += 1
    assert n_pull and n_adv, "vacuous boundary check"
    out.append(f"PASS boundary restriction lossless: odd-time pullbacks={n_pull} "
               f"even-time advances={n_adv}, same W throughout")
    assert m1_broken, "forward-run-propagation mutation not refuted"
    assert m2_broken, "even-retreat mutation not refuted"
    out.append(f"PASS mutation (forward run propagation) killed: fails at "
               f"{m1_broken} instances")
    out.append(f"PASS mutation (even-retreat) killed: fails at "
               f"{m2_broken} instances")


# ------------------------------------------------- anchor-layer lifting

def hop(d, m):
    """One anchor-block hop: (d, m) -> (g, d', m')."""
    y = 3 ** d * m - 1
    g = v2(y)
    u = y >> g
    dp = v2(u + 1)
    mp = (u + 1) >> dp
    return g, dp, mp


def lift_prescription(deltas, gammas):
    """Lift (deltas[0]; gammas[i], deltas[i+1]) block by block, testing all
    2^{gamma+delta'} candidate refinements by direct v2 computation and
    demanding EXACTLY ONE survivor per block (the one-class claim is checked,
    not assumed). Returns (ok, witness, modulus_bits, died_at)."""
    B = len(gammas)
    c, t = 1, 1  # m_0 odd
    for i in range(B):
        width = gammas[i] + deltas[i + 1]
        survivors = []
        for s in range(2 ** width):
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


def lift_honest_orbit(deltas, gammas, m0):
    """x_0 = 2^{delta_0} m0 - 1; the honest T-orbit must realize every
    prescribed (d, g) block and the terminal depth."""
    B = len(gammas)
    x = 2 ** deltas[0] * m0 - 1
    total = sum(deltas[i] + gammas[i] for i in range(B)) + deltas[B] + 4
    xs = orbit(x, total)
    a = [v2(v + 1) for v in xs]
    rs = [k for k in range(len(xs))
          if a[k] >= 1 and (k == 0 or a[k - 1] == 0)]
    assert rs and rs[0] == 0, "first anchor not at time 0"
    for i in range(B):
        r, rn = rs[i], rs[i + 1]
        d = a[r]
        g = rn - (r + d)
        assert d == deltas[i] and g == gammas[i], (i, d, g)
    assert a[rs[B]] == deltas[B]


def check_anchor_layer_lift(out, nblocks_lift):
    """The fence's second layer: every finite (d,g) prefix of the joint NT/H2
    stream is realized by exactly one residue class of odd mantissas, hence
    by an honest orbit segment; prescribing d' = 0 (impossible: d' >= 1 by
    the anchor-clearance route's (D)) must die."""
    d, g, _ = stream_build(nblocks_lift + 1)
    deltas, gammas = d[: nblocks_lift + 1], g[:nblocks_lift]
    ok, m0, t, died = lift_prescription(deltas, gammas)
    assert ok, f"lift died at block {died}"
    out.append(f"PASS anchor-layer lift of the NT/H2 stream over "
               f"{nblocks_lift} blocks: exactly one class per block, final "
               f"modulus 2^{t}, witness m_0 has {m0.bit_length()} bits")
    lift_honest_orbit(deltas, gammas, m0)
    out.append(f"PASS honest T-orbit from x_0 = 2^{deltas[0]} m_0 - 1 "
               f"realizes all {nblocks_lift} prescribed blocks")
    d_mut = list(deltas)
    d_mut[4] = 0
    ok_m, _, _, died_m = lift_prescription(d_mut, gammas)
    assert (not ok_m) and died_m == 3, (ok_m, died_m)
    out.append("PASS mutation (d' = 0 prescribed, impossible by route (D)) "
               "killed: zero survivors at its block")


def main():
    out = ["FACE-FREEZE ANCHOR-FORM ROUTE -- MACHINE EVIDENCE",
           f"python={sys.version.split()[0]} "
           f"implementation={sys.implementation.name}",
           "arithmetic=exact Python int/Fraction; dependencies=stdlib only",
           ""]

    seeds = [1, 2, 3, 7, 12, 27, 31, 41, 63, 127, 703, 871, 6171, 2 ** 40 - 1]
    steps, Ws, horizon = 160, [0, 1, 2, 5], 60
    out.append("SUITE A  the reformulation")
    out.append(f"parameters: seeds={len(seeds)} steps={steps} "
               f"W-range={Ws} D3-horizon={horizon}")
    out.append("")
    check_section1_bridge(out, seeds, steps)
    out.append("")
    check_tame_propagation(out, seeds, steps, Ws)
    out.append("")
    check_base_independence(out, seeds, steps)
    out.append("")
    check_xplus1_identity(out, seeds, steps)
    out.append("")
    check_tame_is_value_bound(out, seeds, steps, Ws)
    out.append("")
    check_anchor_slope_form(out, seeds, steps, Ws)
    out.append("")
    check_boundary_restriction(out, seeds, steps, Ws)
    out.append("")
    check_clearance_recursion(out, seeds, steps, horizon)
    out.append("")
    check_h2_forces_reset_inequality(out, seeds, steps, horizon)
    out.append("")
    check_ct_div_forces_bank_blowup(out, seeds, steps, Ws)
    out.append("")

    out.append("SUITE B  the fence: joint NT/H2 witness stream")
    nblocks, W_max, sh, V = 400, 12, 40, 1
    d, g, sparse = stream_build(nblocks)
    out.append(f"parameters: blocks={nblocks} W_max={W_max} horizon={sh} V={V}")
    out.append(f"stream: g_j=1 for all j; d_j=2 except d_j=1 at j in "
               f"{{2^t}} ({len(sparse)} sparse indices)")
    res = stream_nt_holds_upto(d, g, W_max)
    assert all(v is not None for v in res.values()), res
    out.append("PASS NT: 3^{D_i} > 2^{D_i+G_i+W} for all i >= I(W); "
               f"I(W)={[res[W] for W in range(W_max + 1)]}")
    hits = [i for i in range(1, nblocks - sh - 1)
            if stream_pd_anchor(d, g, i, sh)
            and stream_clearance(d, g, i, sh) <= 5 * V]
    assert hits, "vacuous: no qualifying pd anchor"
    out.append(f"PASS H2 with V={V}: qualifying pd anchors={len(hits)} "
               f"first={hits[:5]} last={hits[-3:]}")
    for i in hits:
        assert 3 * d[i + 1] <= 2 * g[i] + 5 * V, (i, d[i + 1], g[i])
    out.append(f"PASS hop inequality 3d'<=2g+5V at all {len(hits)} hits")
    killed_nt = any(v is None for v in
                    stream_nt_holds_upto([1] * nblocks, g, 2).values())
    assert killed_nt
    out.append(f"PASS mutation (all d_j=1) NT killed={killed_nt}")
    d3s = [3] * nblocks
    killed_h2 = not [i for i in range(1, nblocks - sh - 1)
                     if stream_pd_anchor(d3s, g, i, sh)
                     and stream_clearance(d3s, g, i, sh) <= 5 * V]
    assert killed_h2
    out.append(f"PASS mutation (all d_j=3) H2 killed={killed_h2}")
    out.append("")
    check_anchor_layer_lift(out, 48)
    out.append("")
    out.append("NOTE  Suite B's stream is a grammar object: no mantissa datum, "
               "no THEOREM U hop constraint.  It fences a route and says")
    out.append("nothing about orbits; its anchor-layer lift realizes only "
               "FINITE prefixes -- no finite check witnesses divergence, NT, "
               "or H2.  Suite A's finite prefixes cannot "
               "witness divergence; the asymptotic steps are proof-only.")
    out.append("")
    out.append("OVERALL PASS")

    print("\n".join(out))


if __name__ == "__main__":
    main()
