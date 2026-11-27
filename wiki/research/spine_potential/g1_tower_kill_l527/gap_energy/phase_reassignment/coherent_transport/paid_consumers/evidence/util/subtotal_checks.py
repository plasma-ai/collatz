"""Matched-subtotal and original-column checks: matched-divisor identity, source-path
floor, ancestral propagation, and the signed refund-coupling first test.

Exact integer/Fraction comparisons decide every inequality; logs are display.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import gcd, log2
import json
import sys
from pathlib import Path

EV = Path(__file__).resolve().parents[3] / 'evidence/util'
sys.path.insert(0, str(EV))
import packet_checks as p  # noqa: E402

val, out, norm, normalize, actual, need = (
    p.val,
    p.out,
    p.norm,
    p.normalize,
    p.actual,
    p.need,
)
fixture = p.fixture_module.fixture


def lg(x):
    return p.lg(F(x)) if not isinstance(x, int) else log2(x)


# ---------------------------------------------------------------- trees
def interval_opt(xs, q=3):
    """Minimum-J interval tree; returns nested tuples of leaf indices."""
    n = len(xs)
    ps = [0]
    for x in xs:
        ps.append(ps[-1] + x)

    @lru_cache(None)
    def solve(a, b):
        if b == a + 1:
            return F(1), a
        s = ps[b] - ps[a]
        best = None
        for k in range(a + 1, b):
            ca, ta = solve(a, k)
            cb, tb = solve(k, b)
            g = out(gcd(ps[k] - ps[a], ps[b] - ps[k]), q)
            c = ca * cb * F(out(s, q), g * g)
            if best is None or c < best[0]:
                best = (c, (ta, tb))
        return best

    return solve(0, n)[1]


def subset_opt(xs, q=3):
    n = len(xs)
    tot = {}

    def total(key):
        if key not in tot:
            tot[key] = sum(xs[i] for i in range(n) if key >> i & 1)
        return tot[key]

    @lru_cache(None)
    def solve(key):
        if key & (key - 1) == 0:
            return F(1), key.bit_length() - 1
        s = total(key)
        bit = key & -key
        a = (key - 1) & key
        best = None
        while a:
            b = key ^ a
            if b and a & bit:
                ca, ta = solve(a)
                cb, tb = solve(b)
                g = out(gcd(total(a), total(b)), q)
                c = ca * cb * F(out(s, q), g * g)
                if best is None or c < best[0]:
                    best = (c, (ta, tb))
            a = (a - 1) & key
        return best

    return solve((1 << n) - 1)[1]


def caterpillar(n):
    t = 0
    for i in range(1, n):
        t = (t, i)
    return t


def leaves(t):
    return [t] if isinstance(t, int) else leaves(t[0]) + leaves(t[1])


# ------------------------------------------------- matched-divisor ledger
def ledger(xs, tree, q=3, strict=True):
    """Exact J, U, L_match, path floor and ancestral propagation."""
    u_final = out(sum(xs), q)
    n = len(xs)
    # natural prefix states u_J = out(t_0+...+t_(J-1)), J=1..n-1
    pre = [0]
    for x in xs:
        pre.append(pre[-1] + x)
    phases = [val(x, q) for x in xs]
    nodes = []  # (sum, support set, parent index, sibling sum)

    def build(t, parent):
        idx = len(nodes)
        sup = frozenset(leaves(t))
        s = sum(xs[i] for i in sup)
        nodes.append(dict(t=t, s=s, sup=sup, parent=parent))
        if not isinstance(t, int):
            a = build(t[0], idx)
            b = build(t[1], idx)
            nodes[idx]['kids'] = (a, b)
        return idx

    build(tree, None)
    for v in nodes:
        if 'kids' in v:
            a, b = v['kids']
            nodes[a]['sib'] = b
            nodes[b]['sib'] = a
    # J by definition
    Jr = F(1)
    G = 1
    for i, v in enumerate(nodes):
        if 'kids' in v:
            a, b = v['kids']
            g = out(gcd(nodes[a]['s'], nodes[b]['s']), q)
            Jr /= g * g
            G *= g
            if v['parent'] is not None:
                Jr *= out(v['s'], q)
    # matched-divisor decomposition
    U = F(1)
    Lm = 1
    L = 1
    for i, v in enumerate(nodes):
        if v['parent'] is None:
            continue
        o = out(v['s'], q)
        os_ = out(nodes[v['sib']]['s'], q)
        gm = gcd(o, os_)
        if 'kids' in v:
            U *= F(o, gm)
        else:
            Lm *= gm
            L *= o
    need(Jr == U / Lm, 'matched-divisor identity J=U-L_match')
    # T4 cross-check
    V = F(1)
    for v in nodes:
        if 'kids' in v:
            a, b = v['kids']
            oa, ob = out(nodes[a]['s'], q), out(nodes[b]['s'], q)
            V *= F(oa * ob, gcd(oa, ob) ** 2)
    need(Jr == V / L, 'T4')
    # path floor on proper source-path nodes (positive rows only)
    floor = []
    if strict and all(x > 0 for x in xs):
        for v in nodes:
            if v['parent'] is None or 0 not in v['sup'] or 'kids' not in v:
                continue
            J = next(i for i in range(1, n) if i not in v['sup'])
            uJ = out(pre[J], q)
            pmin = min(phases[i] for i in v['sup'])
            bound = uJ * q ** (phases[J - 1] - pmin)
            o = out(v['s'], q)
            need(val(v['s'], 2) == val(pre[J], 2), 'path dyadic valuation b_J')
            need(o >= bound, 'source-path floor')
            floor.append(
                dict(
                    J=J,
                    size=len(v['sup']),
                    out_bits=log2(o),
                    uJ_bits=log2(uJ),
                    slack_bits=log2(o) - log2(bound),
                )
            )
        # off-path nodes: Phi_v = -log(out(a')out(b')) <= 0, no carry
        for v in nodes:
            if 'kids' in v and 0 not in v['sup']:
                a, b = v['kids']
                sa, sb = nodes[a]['s'], nodes[b]['s']
                need(val(v['s'], 2) == min(val(sa, 2), val(sb, 2)), 'no 2-carry')
                need(val(v['s'], q) == min(val(sa, q), val(sb, q)), 'no q-carry')
                R, H, g = norm([sa, sb], q)
                need(R == F(1, out(sa // g, q) * out(sb // g, q)), 'off-path Phi')
    # ancestral propagation for every non-root node
    worst = None
    for i, v in enumerate(nodes):
        if v['parent'] is None:
            continue
        o = out(v['s'], q)
        lhs = F(o, gcd(o, u_final))
        rhs = F(1)
        j = i
        while nodes[j]['parent'] is not None:
            oj = out(nodes[j]['s'], q)
            rhs *= F(oj, gcd(oj, out(nodes[nodes[j]['sib']]['s'], q)))
            j = nodes[j]['parent']
        need(lhs <= rhs, 'ancestral propagation')
        gap = lg(rhs) - lg(lhs)
        worst = gap if worst is None else min(worst, gap)
    R, H, g = norm(xs, q)
    return dict(
        m=n - 1,
        N=val(sum(xs), 2),
        Phi=lg(R),
        J=lg(Jr),
        U=lg(U),
        L_match=log2(Lm),
        L=log2(L),
        G=log2(G),
        S=log2(H) + lg(Jr) + log2(G),
        logH=log2(H),
        u_final_bits=log2(u_final),
        min_propagation_slack=worst,
        floor=floor,
    )


def states(xs, q=3):
    pre = 0
    ans = []
    for i, x in enumerate(xs[:-1]):
        pre += x
        ans.append(out(pre, q))
    return ans  # u_1..u_m


# ------------------------------------------------ signed refund coupling
def refund_lattice(xs, k, cols, q=3):
    """Shortest LLL vector M on the given columns with sum M_i t_i == 0 mod u_k
    (u_k the natural state), excluding multiples of a single column when the
    column itself is prime to u_k.  Returns mass bits versus refund bits."""
    import flint

    uk = out(sum(xs[:k]), q)
    if uk == 1:
        return None
    ts = [xs[i] % uk for i in cols]
    d = len(ts)
    # lattice: rows e_i * W + t_i*BIG ; last row uk*BIG
    BIG = uk * 2**8
    rows = []
    for i in range(d):
        r = [0] * (d + 1)
        r[i] = 1
        r[d] = ts[i] * BIG
        rows.append(r)
    r = [0] * (d + 1)
    r[d] = uk * BIG
    rows.append(r)
    red = flint.fmpz_mat(rows).lll()
    best = None
    for i in range(red.nrows()):
        row = [int(red[i, j]) for j in range(d + 1)]
        if row[d] != 0 or not any(row[:d]):
            continue
        M = row[:d]
        need(sum(Mi * xs[c] for Mi, c in zip(M, cols)) % uk == 0, 'refund congruence')
        mass = sum(log2(abs(Mi)) for Mi in M if Mi)
        linf = max(log2(abs(Mi)) for Mi in M if Mi)
        nz = sum(1 for Mi in M if Mi)
        cand = dict(mass_bits=mass, max_entry_bits=linf, support=nz)
        if best is None or mass < best['mass_bits']:
            best = cand
    g1 = min(gcd(uk, out(xs[c], q)) for c in cols)
    return dict(
        k=k,
        columns=d,
        refund_bits=log2(uk),
        single_column_price_bits=log2(uk // g1),
        gaussian_bits_per_entry=log2(uk) / d,
        **best,
    )


def ledger_suite():
    res = {}
    # 1. geometric J=0 calibrations
    geo = []
    for a, b, n in ((2, 1, 12), (8, 5, 8), (27, 17, 6)):
        C = 2**a - 3**b
        xs = [3 ** (b * n)] + [
            C * 2 ** (a * k) * 3 ** (b * (n - 1 - k)) for k in range(n)
        ]
        geo.append(
            dict(
                name=f'geometric_{a}_{b}',
                caterpillar=ledger(xs, caterpillar(len(xs))),
                interval=ledger(xs, interval_opt(xs)),
            )
        )
    res['geometric'] = geo
    # 2. retained fixtures
    fx = []
    for name in ('deep', 'crt'):
        for complete in (False, True):
            xs0, z, N = fixture(name, complete)
            ys = normalize(xs0)
            us = states(ys)
            row = dict(
                name=name,
                completed=complete,
                caterpillar=ledger(ys, caterpillar(len(ys))),
                interval=ledger(ys, interval_opt(ys)),
                state_bits=[round(log2(u), 2) for u in us],
            )
            if len(ys) <= 13:
                row['all_subsets'] = ledger(ys, subset_opt(ys))
            fx.append(row)
            print(name, complete, 'done', flush=True)
    res['fixtures'] = fx
    # 3. small actual rows, all labelled trees
    small = []
    for seed in (27, 703, 837799, 77671, 1117):
        ys = normalize(actual(3, 1, seed, 25))
        if 3 <= len(ys) <= 12:
            small.append(
                dict(
                    seed=seed,
                    all_subsets=ledger(ys, subset_opt(ys)),
                    caterpillar=ledger(ys, caterpillar(len(ys))),
                )
            )
    res['small_actual'] = small
    # 4. controls: q=5 cycle and negative toll (algebraic identities only)
    five = normalize(actual(5, 1, 1, 30), 5)
    res['five_control'] = dict(
        caterpillar=ledger(five, caterpillar(len(five)), 5),
        interval=ledger(five, interval_opt(five, 5), 5),
    )
    neg = normalize(actual(3, -1, 5, 6))
    res['negative_control'] = dict(
        row=neg, caterpillar=ledger(neg, caterpillar(len(neg)))
    )
    neg2 = normalize(actual(3, -1, 17, 22))
    res['negative_control_17'] = dict(
        m=len(neg2) - 1, caterpillar=ledger(neg2, caterpillar(len(neg2)))
    )
    # 5. paid CRT baseline (first-stretch unit-letter split), normalized
    import transport_checks as tc  # noqa: E402

    ar = tc.a.fixture_module.module(
        'consumer_first_split', tc.a.fixture_module.PHASE / 'evidence/arithmetic.py'
    )
    rows = ar.fixture('crt')
    first = rows[0]
    y = first['B']
    letters = []
    for t in range(first['k']):
        x = y - 1
        if x % 2:
            letters = [3 * v for v in letters]
            y = 3 * y // 2
        else:
            letters.append(2**t)
            y = (y + 1) // 2
    xs0, z, N = fixture('crt', True)
    factor = xs0[1] // (first['toll'] * 3 ** first['d'])
    split = [xs0[0]] + [factor * t for t in letters] + xs0[2:]
    need(sum(split) == z, 'paid CRT split')
    g = gcd(*split)
    split = [s // g for s in split]
    try:
        ns = normalize(split)
        res['crt_paid_split'] = dict(
            normalized_m=len(ns) - 1,
            caterpillar=ledger(ns, caterpillar(len(ns))),
            interval=ledger(ns, interval_opt(ns)),
        )
    except AssertionError as e:
        res['crt_paid_split'] = dict(
            error=str(e),
            m=len(split) - 1,
            caterpillar=ledger(split, caterpillar(len(split))),
        )
    print('split done', flush=True)
    # 6. signed refund coupling first test (lattice)
    lat = []
    for name in ('deep', 'crt'):
        for complete in (False, True):
            xs0, z, N = fixture(name, complete)
            ys = normalize(xs0)
            m = len(ys) - 1
            for k in range(2, m + 1):
                for scope, cols in (
                    ('later', list(range(k, m + 1))),
                    ('all_tolls', list(range(1, m + 1))),
                ):
                    if len(cols) < 2:
                        continue
                    r = refund_lattice(ys, k, cols)
                    if r:
                        r.update(name=name, completed=complete, scope=scope)
                        lat.append(r)
            print(name, complete, 'lattice done', flush=True)
    res['refund_lattice'] = lat
    return res
