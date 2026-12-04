"""Literal reverse-shell envelope pruning exact original binary source cells.

For each h=A_s-H(m) in 1..11, the finite literal reverse suffix gives
g<=G_h and the complete weights between H(m) and A_s. Earlier unknown
weights are <=mu_0; later weights are the actual fixed anchor profile.
Their maximum is an upper bound for every shifted-window maximum.
The forward search intersects every prefix with its exact binary residue.
"""

import bisect

from util.critical_supports import iroot, CORE
from util.source_cells import analyse, step
from util.deep_sources import require
from util.integer_profiles import profile


def strict_log_ratio(p, q):
    """Largest integer e with q*2**e < p, including negative e."""
    e = p.bit_length() - q.bit_length()
    if ((q << e) >= p) if e >= 0 else (q >= (p << -e)):
        e -= 1
    return e


def tail(z):
    """Checked finite tail for the explicitly supplied anchors only."""
    ns, aa = [z], []
    for _ in range(2000):
        if ns[-1] == 1:
            return ns, aa
        n, a = step(ns[-1])
        ns.append(n)
        aa.append(a)
    raise AssertionError('explicit anchor tail cap exhausted')


def two_profiles(n, budgets):
    """Literal run-block maxima with exact terminal-one padding."""
    values = [None] * len(budgets)
    A = gain = mx = 0
    while any(v is None for v in values):
        if n == 1:
            return [mx if v is None else v for v in values]
        shifted = n + 1
        h = (shifted & -shifted).bit_length() - 2
        u = shifted >> (h + 1)
        V = 3 ** (h + 1) * u - 1
        v = (V & -V).bit_length() - 1
        cost = h + 1 + v
        for i, B in enumerate(budgets):
            if values[i] is not None:
                continue
            if B <= A + h:
                values[i] = max(mx, gain + 9 * (B - A))
            elif B <= A + cost:
                values[i] = max(mx, gain + 9 * h)
        mx = max(mx, gain + 9 * h)
        gain += 9 * (h + 1) - 10 * v
        A += cost
        n = V >> v
    return values


def immediate_drop(m):
    value = 3 * m + 1
    a = (value & -value).bit_length() - 1
    n1 = value >> a
    require(m >= 33, 'literal finite-core first-comparison formula')
    if a >= 2:
        return True
    H0 = (m**16).bit_length() - 1
    K1 = 1 + (n1**16).bit_length() - 1
    mu0, mu1 = two_profiles(m, [H0, K1])
    return mu1 - mu0 <= 3


def floor_ratio(p, q):
    e = strict_log_ratio(p, q)
    if (p == q << (e + 1)) if e + 1 >= 0 else (p << (-e - 1) == q):
        e += 1
    return e


def suffixes(z):
    todo = [(z, 0, 0, [])]
    leaves = []
    while todo:
        n, j, B, rows = todo.pop()
        if B >= 11:
            leaves.append(rows)
            continue
        if not n % 3:
            continue
        for a in range(1 if n % 3 == 2 else 2, (19 * (j + 1) - 1) // 10 - B + 1, 2):
            m = ((n << a) - 1) // 3
            if m >= 33:
                bn = B + a
                todo.append((m, j + 1, bn, rows + [(bn, 19 * (j + 1) - 10 * bn)]))
    return leaves


def finite_profile(z, budget):
    """Actual literal profile through a finite budget; no convergence premise."""
    require(z > 0 and z % 2 and budget >= 0, 'finite profile domain')
    A = [0]
    w = 0
    mx = [0]
    n = z
    while A[-1] < budget and n != 1:
        n, a = step(n)
        A.append(A[-1] + a)
        w += 19 - 10 * a
        mx.append(max(mx[-1], w))

    def F(q):
        require(0 <= q <= budget, ('finite profile query domain', q, budget))
        return mx[bisect.bisect_right(A, q) - 1]

    return F


def envelope(z, G, first_crossing=False):
    require(4 <= G <= 99, 'literal gain cap domain')
    if first_crossing:
        require(G <= 12, 'first-crossing gain cap')
    Hz = (z**16).bit_length() - 1
    lam = profile(z, Hz)
    D = (lam + G - 1) // 3
    F = finite_profile(z, max(Hz, 17 * D))
    require(F(Hz) == lam, 'finite and run-block profiles agree')
    options = []
    for rows in suffixes(z):
        for h in range(1, 12):
            gh = min(G, min(c for B, c in rows if B >= h))
            if first_crossing:
                gh = min(gh, min(c + 3 for B, c in rows))
            if gh >= 4:
                options.append((h, gh, rows))

    def bound(d):
        if d <= 0:
            return 0
        best = 0
        for h, gh, rows in options:
            if d >= h:
                value = gh + F(d - h)
            else:
                value = max([0] + [gh - c for B, c in rows if h - d <= B < h])
            best = max(best, value)
        return best

    return bound, options, F


def occupied(lo, hi, P, C, A, inverse=None):
    mod = 1 << (A + 1)
    inv = pow(P, -1, mod) if inverse is None else inverse
    r = (((1 << A) - C) * inv) % mod
    first = lo + (r - lo) % mod
    if first > hi:
        return None
    last = hi - (hi - r) % mod
    return first, last, (last - first) // mod + 1


def search(z, G, limit=30000000, singleton_ranks=True, first_crossing=False):
    bound, options, F = envelope(z, G, first_crossing=first_crossing)
    Hz = (z**16).bit_length() - 1
    lam = F(Hz)
    M = iroot(((1 << (8 * (lam + G))) - 1) // z**15, 225)
    D = (lam + G - 1) // 3
    # Occupancy makes P+C/l a product of factors at most 4, so dmax<=17D+1.
    curve = [bound(d) for d in range(17 * D + 2)]
    out = dict(
        z=str(z),
        gain_cap=G,
        lambda_z=lam,
        source_cap=M,
        depth_cap=D,
        options=len(options),
        curve_first60=curve[:60],
        visits=0,
        guard_cuts=0,
        empty_cells=0,
        singletons=0,
        depth_cuts=0,
        exact_anchor_hits=[],
        max_depth=0,
        complete=False,
        singleton_rank_checks=0,
        singleton_rank_drops=0,
        singleton_full_windows=0,
        core_cuts=0,
        counts=dict(first_letter=0, guard=0, rank=0, depth=0, core=0),
    )
    initial = occupied(CORE, M, 1, 0, 0)
    if initial is None:
        out['complete'] = True
        return out
    out['initial_source_count'] = initial[2]
    stack = [(*initial, 0, 1, 0, 0)]
    while stack:
        lo, hi, count, t, P, C, A = stack.pop()
        out['visits'] += 1
        out['max_depth'] = max(out['max_depth'], t)
        if out['visits'] % 2000000 == 0:
            print(
                'PROGRESS',
                z,
                out['visits'],
                len(stack),
                out['singleton_rank_checks'],
                flush=True,
            )
        if t:
            raw = (z << A) - C
            if raw % P == 0:
                m = raw // P
                if lo <= m <= hi and m % 2:
                    d = analyse(m, detail=True)
                    row = dict(
                        m=str(m),
                        time=t,
                        first=d['first_rank_drop'],
                        support=d['argmax'][1],
                        T=d['T'],
                    )
                    require(
                        d['first_rank_drop'] is not None, 'candidate P16 failure found'
                    )
                    out['exact_anchor_hits'].append(row)
            num = P * lo + C
            dmax = floor_ratio(num**16, lo**16) - 15 * A + 1
            gain = curve[dmax] if 0 <= dmax < len(curve) else bound(dmax)
            exponent = gain - 19 * t
            lhs = num**10
            rhs = lo**10
            fails = (
                (lhs << exponent < rhs) if exponent >= 0 else (lhs < rhs << -exponent)
            )
            if fails:
                out['guard_cuts'] += 1
                out['counts']['guard'] += count
                continue
        if t >= D:
            out['depth_cuts'] += 1
            out['counts']['depth'] += count
            continue
        if out['visits'] >= limit:
            out['pending_states'] = len(stack) + 1
            out['remaining_sources'] = count + sum(row[2] for row in stack)
            require(
                sum(out['counts'].values()) + out['remaining_sources'] == initial[2],
                'exact coverage partition at visit cap',
            )
            return out
        if (P * hi + C) >> A < 33:
            out['core_cuts'] += 1
            out['counts']['core'] += count
            continue
        if count == 1 and singleton_ranks:
            out['singleton_rank_checks'] += 1
            drop = immediate_drop(lo)
            if not drop:
                out['singleton_full_windows'] += 1
                drop = analyse(lo)['first_rank_drop'] is not None
            if drop:
                out['singleton_rank_drops'] += 1
                out['counts']['rank'] += 1
                continue
        Pn, Cn = 3 * P, 3 * C + (1 << A)
        if count == 1:
            out['singletons'] += 1
            n = (P * lo + C) >> A
            value = 3 * n + 1
            a = (value & -value).bit_length() - 1
            stack.append((lo, hi, 1, t + 1, Pn, Cn, A + a))
            continue
        nmax = (P * hi + C) >> A
        maxa = (3 * nmax + 1).bit_length() - 1
        choices = (1,) if t == 0 else range(1, maxa + 1)
        inv = pow(Pn, -1, 1 << (A + maxa + 1))
        children = []
        for a in choices:
            cell = occupied(lo, hi, Pn, Cn, A + a, inv)
            if cell is None:
                out['empty_cells'] += 1
                continue
            children.append((*cell, t + 1, Pn, Cn, A + a))
        covered = sum(row[2] for row in children)
        if t == 0:
            out['counts']['first_letter'] += count - covered
        else:
            require(covered == count, 'exact complete child valuation partition')
        stack.extend(reversed(children))
    out['complete'] = True
    require(
        sum(out['counts'].values()) == initial[2], 'complete original-source census'
    )
    return out
