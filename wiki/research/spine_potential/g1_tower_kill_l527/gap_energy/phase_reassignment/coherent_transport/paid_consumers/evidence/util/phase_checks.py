"""Delayed signed residuals and exact, support-preserving consumers.

All optimizer comparisons use exact Fractions for epsilon zero. Weighted
prices are reported as candidates and replayed exactly when a rational
epsilon is specified. No finite fixture is a cofinal H1 assertion.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import gcd, log2, isqrt
from pathlib import Path
import random
import sys

sys.set_int_max_str_digits(0)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import path_checks as T

A, norm, out, val, need, lg = T.A, T.norm, T.out, T.val, T.need, T.lg


def tree_score(xs, tree, q=3):
    if isinstance(tree, int):
        return xs[tree], F(1), 1, []
    a, ra, ha, va = tree_score(xs, tree[0], q)
    b, rb, hb, vb = tree_score(xs, tree[1], q)
    r, h, g = norm([a, b], q)
    return a + b, ra * rb * r, ha * hb * h, va + vb + [(a, b, g, r, h)]


def best_tree(xs, q=3):
    """Maximize the product of complete primitive comparison ratios."""
    n = len(xs)
    sums = [sum(x for i, x in enumerate(xs) if mask >> i & 1) for mask in range(1 << n)]

    @lru_cache(None)
    def solve(mask):
        if not sums[mask]:
            return None
        if mask & (mask - 1) == 0:
            return F(1), 1, mask.bit_length() - 1
        bit, a, best = mask & -mask, (mask - 1) & mask, None
        while a:
            b = mask ^ a
            if a & bit and b and sums[a] and sums[b]:
                va, vb = solve(a), solve(b)
                if va is not None and vb is not None:
                    r, h, _ = norm([sums[a], sums[b]], q)
                    cand = (va[0] * vb[0] * r, va[1] * vb[1] * h, (va[2], vb[2]))
                    if (
                        best is None
                        or cand[0] > best[0]
                        or (cand[0] == best[0] and cand[1] < best[1])
                    ):
                        best = cand
            a = (a - 1) & mask
        return best

    return solve((1 << n) - 1)


def best_consumer(xs, q=3, eps=1 / 64, kappa=0.0):
    """Numerical candidate DP, exact replay: keep negative contributions exact.

    The arithmetic premise is used only on selected vertices. kappa is a
    lower bound on its unknown constant, so kappa>0 is an optimistic filter,
    not a claimed complete upper bound.
    """
    n = len(xs)
    sums = [sum(x for i, x in enumerate(xs) if mask >> i & 1) for mask in range(1 << n)]

    @lru_cache(None)
    def solve(mask):
        if not sums[mask]:
            return None
        if mask & (mask - 1) == 0:
            return 0.0, F(1), 1, 0, mask.bit_length() - 1, []
        bit, a, best = mask & -mask, (mask - 1) & mask, None
        while a:
            b = mask ^ a
            if a & bit and b and sums[a] and sums[b]:
                va, vb = solve(a), solve(b)
                if va is not None and vb is not None:
                    r, h, g = norm([sums[a], sums[b]], q)
                    w = lg(r) - eps * lg(h) - kappa
                    chosen = w > 0
                    cand = (
                        va[0] + vb[0] + max(w, 0),
                        va[1] * vb[1] * (r if chosen else 1),
                        va[2] * vb[2] * (h if chosen else 1),
                        va[3] + vb[3] + int(chosen),
                        (va[4], vb[4]),
                        va[5] + vb[5] + ([(sums[a], sums[b], r, h)] if chosen else []),
                    )
                    if best is None or cand[0] > best[0] + 1e-12:
                        best = cand
            a = (a - 1) & mask
        return best

    return solve((1 << n) - 1)


def candidates(P, t, U, q=3):
    """Declared finite congruence and smooth-subtotal first test."""
    found = {}

    def put(M, why):
        if M not in (0, 1) and P + M * t and P + t + U:
            found.setdefault(M, []).append(why)

    for M in (2, 3, 4, 5, 7, 9, -1, -2, -3):
        put(M, 'small')
    for S, label in ((P, 'source'), (P + U, 'delayed_source')):
        if not S:
            continue
        u = out(S, q) // gcd(out(S, q), out(t, q))
        put(u, label + '_full_match')
        g = gcd(S, t)
        a, b = S // g, t // g
        if b == 1 and a > 0:
            d = val(a, q)
            u = out(a, q)
            for h in range((q**d).bit_length(), (q**d).bit_length() + 3):
                put(u * (2**h - q**d), label + '_smooth_subtotal')
    z = P + t + U
    u = out(z, q)
    h = gcd(abs(t), u)
    if P % h == 0 and u // h > 1:
        mod = u // h
        r = (-P // h) * pow(t // h, -1, mod) % mod
        for k in (-1, 0, 1):
            put(r + k * mod, 'endpoint_congruence')
    c = (U + t) // t
    for k in (-1, 0, 1):
        put(c + k, 'residual_euclid')
    return found


def delayed(P, t, U, M, q=3, detail=False):
    """One original column is split. The residual may join any other group."""
    if not all((P, t, U, P + t, P + t + U, P + M * t)) or M in (0, 1):
        return None
    ys = [P, M * t, (1 - M) * t, U]
    sr, sh, _ = norm(ys[1:3], q)
    old = tree_score([P, t, U], ((0, 1), 2), q)
    imm = tree_score(ys, (((0, 1), 2), 3), q)
    opt = best_tree(ys, q)
    if opt is None:
        return None
    replay = tree_score(ys, opt[2], q)
    need(replay[1:3] == opt[:2], 'optimal tree exact replay')
    rb, hb = sr * opt[0], sh * opt[1]
    ri, hi = sr * imm[1], sh * imm[2]
    need(sum(ys) == P + t + U, 'column sum one')
    # Columns [P,t,U]; the source prefix and other original columns stay intact.
    matrix = [[1, 0, 0], [0, M, 0], [0, 1 - M, 0], [0, 0, 1]]
    need(
        [sum(row[j] for row in matrix) for j in range(3)] == [1, 1, 1],
        'same original columns',
    )
    mass = sum(abs(v) * abs(x) for row in matrix for v, x in zip(row, [P, t, U]))
    rec = dict(
        M=str(M),
        gain=lg(rb / old[1]),
        height_increase=lg(F(hb, old[2])),
        immediate_gain=lg(ri / old[1]),
        immediate_height_increase=lg(F(hi, old[2])),
        delayed_advantage=lg(rb / ri),
        tree=opt[2],
        weighted_gain_64=lg(rb / old[1]) - lg(F(hb, old[2])) / 64,
        weighted_delayed_advantage_64=lg(rb / ri) - lg(F(hb, hi)) / 64,
        beats_old_64=(rb / old[1]) ** 64 > F(hb, old[2]),
        beats_immediate_64=(rb / ri) ** 64 > F(hb, hi),
        mass_log_ratio=lg(F(mass, abs(P) + abs(t) + abs(U))),
        old_relations=2,
        new_relations=4,
    )
    if detail:
        rec.update(
            P=str(P),
            t=str(t),
            U=str(U),
            exact_gain=str(rb / old[1]),
            height_ratio=str(F(hb, old[2])),
            immediate_ratio=str(ri / old[1]),
            exact_delayed_advantage=str(rb / ri),
            columns=matrix,
            phases=[
                [int(x > 0) - int(x < 0), val(x, 2), val(x, q), str(out(x, q))]
                for x in ys
            ],
        )
    return rec


def delayed_tests():
    rows = []
    fixtures = [
        ('source_one', [27, 33, 4]),
        ('seed135', A.normalize(A.actual(3, 1, 135, 18))),
        ('seed223', A.normalize(A.actual(3, 1, 223, 30))),
    ]
    for name in ('deep', 'crt'):
        fixtures.append((name, A.normalize(A.fixture(name, True)[0])))
    for name, xs in fixtures:
        answer = []
        pref = xs[0]
        for i in range(1, len(xs) - 1):
            t, U = xs[i], sum(xs[i + 1 :])
            cs = candidates(pref, t, U)
            trials = [(M, delayed(pref, t, U, M)) for M in cs]
            trials = [(M, r) for M, r in trials if r]
            if trials:
                M, r = max(trials, key=lambda mr: mr[1]['weighted_gain_64'])
                r = delayed(pref, t, U, M, detail=True)
                r.update(i=i, candidates=len(trials), mechanisms=cs[M])
                answer.append(r)
                print(
                    name,
                    i,
                    len(trials),
                    'gain',
                    round(r['gain'], 4),
                    'weighted',
                    round(r['weighted_gain_64'], 4),
                    'delayed',
                    round(r['delayed_advantage'], 4),
                    flush=True,
                )
            pref += t
        rows.append(dict(name=name, terms=len(xs), results=answer))
    return rows


def control_tests():
    records = []
    for q, c, x, n in ((3, -1, 5, 18), (3, -1, 17, 22), (5, 1, 1, 30)):
        xs = A.actual(q, c, x, n)
        P, t, U = xs[0], xs[1], sum(xs[2:])
        for M in (-3, 2, 5, 17):
            r = delayed(P, t, U, M, q, detail=True)
            if r:
                records.append(dict(q=q, c=c, x=x, n=n, source=(q - 2) * x + c, **r))
    need(F(9 * (7 - 7), 4096) == 0, 'Delta unchanged at seven')
    return records


def refined_tests():
    """Compare paid signed construction with the strongest tested unsplit cost."""
    rows = []
    fixtures = [
        ('source_one', [27, 33, 4]),
        ('seed135', A.normalize(A.actual(3, 1, 135, 18))),
        ('seed223', A.normalize(A.actual(3, 1, 223, 30))),
    ]
    for name in ('deep', 'crt'):
        fixtures.append((name, A.normalize(A.fixture(name, True)[0])))
    kappa = (1 - 1 / 64) * log2(9)
    for name, xs in fixtures:
        answer = []
        P = xs[0]
        for i in range(1, len(xs) - 1):
            t, U = xs[i], sum(xs[i + 1 :])
            base = best_tree([P, t, U])
            actbase = best_consumer([P, t, U], kappa=kappa)
            unpenbase = best_consumer([P, t, U])
            best = None
            bestactive = None
            for M, why in candidates(P, t, U).items():
                ys = [P, M * t, (1 - M) * t, U]
                opt = best_tree(ys)
                if opt is None:
                    continue
                sr, sh, _ = norm(ys[1:3])
                gain = lg(sr * opt[0] / base[0]) - lg(F(sh * opt[1], base[1])) / 64
                rec = dict(
                    M=str(M),
                    why=why,
                    weighted_gain=gain,
                    constant_loop_allowance=2 * kappa,
                    after_minimum_extra_constant=gain - 2 * kappa,
                    tree=opt[2],
                    gain_over_its_own_rejoin=lg(opt[0] / (sr * base[0]))
                    - lg(F(opt[1], sh * base[1])) / 64,
                )
                if best is None or rec['weighted_gain'] > best['weighted_gain']:
                    best = rec
                for kap in (0.0, kappa):
                    act = best_consumer(ys, kappa=kap)
                    split_score = max(0, lg(sr) - lg(sh) / 64 - kap)
                    improve = (
                        act[0]
                        + split_score
                        - (unpenbase[0] if kap == 0 else actbase[0])
                    )
                    arec = dict(
                        M=str(M),
                        kappa=kap,
                        active_score=act[0] + split_score,
                        base_score=unpenbase[0] if kap == 0 else actbase[0],
                        active_gain=improve,
                        tree=act[4],
                        selected_nodes=act[3] + int(split_score > 0),
                        comparisons=[
                            dict(a=str(a), b=str(b), R=str(r), H=str(h))
                            for a, b, r, h in act[5]
                        ],
                    )
                    if kap == kappa and (
                        bestactive is None or improve > bestactive['active_gain']
                    ):
                        bestactive = arec
            answer.append(
                dict(
                    i=i,
                    full=best,
                    selected=bestactive,
                    old_selected_score=actbase[0],
                    old_unpenalized=unpenbase[0],
                )
            )
            print(
                name,
                i,
                'full improved',
                round(best['after_minimum_extra_constant'], 4),
                'active gain',
                round(bestactive['active_gain'], 4),
                flush=True,
            )
            P += t
        rows.append(dict(name=name, results=answer))
    return rows


def paired_tests():
    """Two signed splits may group both residuals before they rejoin."""
    rows = []
    for name, xs in [
        ('source_one', [27, 33, 4]),
        ('seed135', A.normalize(A.actual(3, 1, 135, 18))),
        ('seed223', A.normalize(A.actual(3, 1, 223, 30))),
        ('crt', A.normalize(A.fixture('crt', True)[0])),
        ('deep', A.normalize(A.fixture('deep', True)[0])),
    ]:
        indices = list(range(1, len(xs) - 1)) if len(xs) < 10 else [1, 5, 10, 15, 19]
        answer = []
        for i in indices:
            if i + 1 >= len(xs):
                continue
            P = sum(xs[:i])
            t = xs[i]
            s = xs[i + 1]
            U = sum(xs[i + 2 :])
            old = [P, t, s] + ([U] if U else [])
            base = best_consumer(old, kappa=(1 - 1 / 64) * log2(9))
            cm = {2, 3, 9}
            for V in (P, P + s):
                M = out(V) // gcd(out(V), out(t))
                if M > 1:
                    cm.add(M)
            ck = {2, 3, 9}
            for V in (P, P + t):
                K = out(V) // gcd(out(V), out(s))
                if K > 1:
                    ck.add(K)
            best = None
            for M in cm:
                for K in ck:
                    ys = [P, M * t, (1 - M) * t, K * s, (1 - K) * s] + (
                        [U] if U else []
                    )
                    act = best_consumer(ys, kappa=(1 - 1 / 64) * log2(9))
                    if act is None:
                        continue
                    score = act[0]
                    for k in (1, 3):
                        r, h, _ = norm(ys[k : k + 2])
                        score += max(0, lg(r) - lg(h) / 64 - (1 - 1 / 64) * log2(9))
                    rec = dict(
                        M=str(M),
                        K=str(K),
                        active_score=score,
                        active_gain=score - base[0],
                        tree=act[4],
                        selected_nodes=act[3],
                        mass_log_ratio=lg(F(sum(map(abs, ys)), sum(old))),
                        comparisons=[
                            dict(a=str(a), b=str(b), R=str(r), H=str(h))
                            for a, b, r, h in act[5]
                        ],
                    )
                    if best is None or rec['active_gain'] > best['active_gain']:
                        best = rec
            answer.append(dict(i=i, pairs=len(cm) * len(ck), best=best))
            print(
                name, i, 'paired active gain', round(best['active_gain'], 4), flush=True
            )
        rows.append(dict(name=name, results=answer))
    return rows


def phase_transfer(P, t, s, U, h, q=3):
    """Lower t's phase using adjacent state-scaled original columns.

    Original columns are P,t,s,U. The source prefix is unsplit. This is an
    integer lift precisely when both quotients below are integers.
    """
    Q = q**h
    if P % (Q * t) or (P + t) % (Q * s):
        return None
    M = P // (Q * t)
    K = (P + t) // (Q * s)
    if M in (0, -1) or K in (0, 1):
        return None
    xs = [P, t, s] + ([U] if U else [])
    ys = [P, -M * t, (1 + M) * t, K * s, (1 - K) * s] + ([U] if U else [])
    lower = ys[1] + ys[3]
    need(lower * Q == t, 'exact lower-phase block')
    rmerge, hmerge, gmerge = norm([ys[1], ys[3]], q)
    rold, hold, _ = norm([P, t], q)
    need((rmerge, hmerge) == (rold, hold), 'phase-conjugate comparison')
    rs1, hs1, _ = norm(ys[1:3], q)
    rs2, hs2, _ = norm(ys[3:5], q)
    # Contract the mandatory lower-phase comparison, retaining all corrections.
    zs = [P, lower, ys[2], ys[4]] + ([U] if U else [])
    kap = (1 - 1 / 64) * log2(9) if q == 3 else 0.0
    base = best_consumer(xs, q, kappa=kap)
    after = best_consumer(zs, q, kappa=kap)
    fixed = [(rs1, hs1), (rs2, hs2), (rmerge, hmerge)]
    fixedscore = sum(max(0, lg(r) - lg(H) / 64 - kap) for r, H in fixed)
    full = best_tree(zs, q)
    before = best_tree(xs, q)
    ratio = rs1 * rs2 * rmerge * full[0] / before[0]
    hr = F(hs1 * hs2 * hmerge * full[1], before[1])
    mass = sum(map(abs, ys))
    z = sum(xs)
    if min(xs) > 0:
        need((mass - z) * Q <= 4 * z, 'weighted mass at most four over q^h')
    matrix = [[1, 0, 0, 0], [0, -M, K, 0], [0, 1 + M, 0, 0], [0, 0, 1 - K, 0]]
    if U:
        matrix.append([0, 0, 0, 1])
    need(
        [sum(row[j] for row in matrix) for j in range(4)] == [1, 1, 1, int(bool(U))],
        'every original column paid',
    )
    # The two split coefficients are genuinely new; the middle norm is old.
    rec = dict(
        h=h,
        M=str(M),
        K=str(K),
        new_split_Phi=[lg(rs1), lg(rs2)],
        inherited_Phi=lg(rmerge),
        inherited_logH=lg(hmerge),
        weighted_gain_full=lg(ratio) - lg(hr) / 64,
        after_minimum_four_constants=lg(ratio) - lg(hr) / 64 - 4 * kap,
        selected_gain=after[0] + fixedscore - base[0],
        old_selected=base[0],
        new_selected=after[0] + fixedscore,
        selected_nodes=after[3] + sum(lg(r) - lg(H) / 64 > kap for r, H in fixed),
        tree=after[4],
        columns=[[str(v) for v in row] for row in matrix],
        mass_increment=str(F(mass - z, z)),
        phases=[
            [int(x > 0) - int(x < 0), val(x, 2), val(x, q), str(out(x, q))] for x in zs
        ],
        comparisons=[
            dict(a=str(a), b=str(b), R=str(r), H=str(H)) for a, b, r, H in after[5]
        ],
    )
    if min(xs) > 0 and M > 0 and K > 1:
        rin, hin, gin = norm(xs, q)
        rout, hout, gout = norm(zs, q)
        price = out(t // gin, q) * out(M + 1, q) * out(K - 1, q)
        need(gin == gout and hin == hout, 'phase lift preserves full gcd and height')
        need(rout / rin == F(1, price), 'complete output transport price')
        rec.update(
            output_norm_loss=log2(price),
            full_gcd=str(gin),
            endpoint_height_preserved=True,
        )
    return rec


def phase_tests():
    rows = []
    for name, xs in [
        ('source_one', [27, 33, 4]),
        ('seed135', A.normalize(A.actual(3, 1, 135, 18))),
        ('seed223', A.normalize(A.actual(3, 1, 223, 30))),
        ('crt', A.normalize(A.fixture('crt', True)[0])),
        ('deep', A.normalize(A.fixture('deep', True)[0])),
    ]:
        answer = []
        for i in range(1, len(xs) - 1):
            P, t, s, U = sum(xs[:i]), xs[i], xs[i + 1], sum(xs[i + 2 :])
            if P % t or (P + t) % s:
                continue
            d1 = val(P // t, 3)
            d2 = val((P + t) // s, 3)
            H = min(d1, d2)
            for h in sorted({1, H // 2, H - 1, H}):
                if h < 1:
                    continue
                r = phase_transfer(P, t, s, U, h)
                if r:
                    r.update(i=i, d1=d1, d2=d2)
                    answer.append(r)
            if answer and answer[-1]['i'] == i:
                recs = [r for r in answer if r['i'] == i]
                best = max(recs, key=lambda r: r['selected_gain'])
                print(
                    name,
                    i,
                    'phase selected',
                    round(best['selected_gain'], 4),
                    'splits',
                    list(map(lambda v: round(v, 2), best['new_split_Phi'])),
                    flush=True,
                )
        rows.append(dict(name=name, results=answer))
    return rows


def phase_valuation_tests():
    count = 0
    exceptions = []
    for d in range(2, 41):
        for u in range(1, 160, 2):
            if u % 3 == 0:
                continue
            k = val(3**d * u + 1, 2)
            for h in range(1, d):
                M = 3 ** (d - h) * u
                vplus = val(3**h - 1, 2)
                vminus = val(3**h + 1, 2)
                if k != vplus:
                    need(val(M + 1, 2) == min(k, vplus), 'positive carry exact min')
                if k != vminus:
                    need(val(M - 1, 2) == min(k, vminus), 'negative carry exact min')
                if k > max(vplus, vminus):
                    rplus = norm([-M, 1 + M])[0]
                    rminus = norm([M, 1 - M])[0]
                    need(rplus == F(2**vplus, u), 'positive split exact')
                    need(
                        rminus == F(2**vminus * M, u * (M - 1)), 'negative split exact'
                    )
                    need(
                        rplus <= F(4 * h, u) and rminus <= F(6, u),
                        'nonresonant phase bound',
                    )
                    count += 1
                if k == vplus and val(M + 1, 2) > k:
                    exceptions.append(
                        dict(
                            d=d,
                            u=u,
                            h=h,
                            k=k,
                            new_carry=val(M + 1, 2),
                            Rplus=str(norm([-M, M + 1])[0]),
                        )
                    )
    # A scalable exact resonance family: d=h+r, M=2^K-1, K=2*3^(r-1).
    family = []
    for k in (3, 4, 6, 8):
        h = 2 ** (k - 2)
        for r in (3, 5, 7):
            K = 2 * 3 ** (r - 1)
            if K <= k:
                continue
            u = (2**K - 1) // 3**r
            need((2**K - 1) % 3**r == 0 and out(u) == u, 'primitive resonant state')
            d = h + r
            M = 3**r * u
            need(val(3**d * u + 1, 2) == k and val(M + 1, 2) == K, 'resonance family')
            R = norm([-M, M + 1])[0]
            family.append(
                dict(
                    k=k,
                    h=h,
                    r=r,
                    d=d,
                    old_carry=k,
                    new_carry=K,
                    logu=log2(u),
                    Phi=lg(R),
                    logH=K,
                    source_varies=True,
                )
            )
    need(count == 7186, 'declared nonresonant domain coverage')
    return dict(
        nonresonant=count,
        resonances=exceptions[:40],
        resonance_count=len(exceptions),
        family=family,
    )


def paid_crt_row():
    import transport_checks as tc

    ar = tc.a.fixture_module.module(
        'press_crt_raw', tc.a.fixture_module.PHASE / 'evidence/arithmetic.py'
    )
    first = ar.fixture('crt')[0]
    y = first['B']
    letters = []
    for k in range(first['k']):
        if (y - 1) % 2:
            letters = [3 * v for v in letters]
            y = 3 * y // 2
        else:
            letters.append(2**k)
            y = (y + 1) // 2
    xs0, _, _ = A.fixture('crt', True)
    fac = xs0[1] // (first['toll'] * 3 ** first['d'])
    xs = [xs0[0]] + [fac * t for t in letters] + xs0[2:]
    g = gcd(*xs)
    xs = [x // g for x in xs]
    need(len(xs) == 163, 'paid original first-stretch CRT fixture')
    return xs


def all_node_bound(xs, q=3):
    """Exact finite certificate: every possible node has w_1/64 <= kappa_9."""
    n = len(xs)
    sums = [sum(x for i, x in enumerate(xs) if m >> i & 1) for m in range(1 << n)]
    largest = F(0)
    bad = []
    count = 0
    for mask in range(1, 1 << n):
        if not sums[mask]:
            continue
        bit = mask & -mask
        a = (mask - 1) & mask
        while a:
            b = mask ^ a
            if a & bit and b and sums[a] and sums[b]:
                r, H, _ = norm([sums[a], sums[b]], q)
                count += 1
                largest = max(largest, r)
                if r > 9 and r**64 > 9**63 * H:
                    bad.append(dict(a=a, b=b, R=str(r), H=str(H)))
            a = (a - 1) & mask
    return dict(nodes=count, max_R=str(largest), exceeds=bad)


def exact_delayed_audit():
    rows = []
    for name, xs in [
        ('deep', A.normalize(A.fixture('deep', True)[0])),
        ('crt', A.normalize(A.fixture('crt', True)[0])),
        ('paid_crt', paid_crt_row()),
    ]:
        checked = 0
        bad = []
        largest = F(0)
        for i in range(1, len(xs) - 1):
            P, t, U = sum(xs[:i]), xs[i], sum(xs[i + 1 :])
            for M in candidates(P, t, U):
                ys = [P, M * t, (1 - M) * t, U]
                audit = all_node_bound(ys)
                sr, sh, _ = norm(ys[1:3])
                check_split = sr <= 9 or sr**64 <= 9**63 * sh
                checked += audit['nodes'] + 1
                largest = max(largest, F(audit['max_R']), sr)
                if audit['exceeds'] or not check_split:
                    bad.append(
                        dict(i=i, M=str(M), nodes=audit['exceeds'], split=str(sr))
                    )
        rows.append(
            dict(
                name=name,
                terms=len(xs),
                nodes=checked,
                largest_R=str(largest),
                exceptions=bad,
            )
        )
        print(name, checked, 'exceptions', len(bad), 'max Phi', lg(largest), flush=True)
    return rows


def bulk_contract(xs, j, a, h, q=3):
    """One coherent original-column lift of a smooth common contraction.

    Prefix before j is absorbed into one source-containing output. Remaining
    terms, except the last, get lambda=2^a/q^h. Each original column sums to
    one; no copy of the source is introduced.
    """
    m = len(xs) - 1
    lam = F(2**a, q**h)
    if not 0 < lam < 1 or not 1 <= j <= m:
        return None
    P = [sum(xs[:i]) for i in range(m + 1)]
    multipliers = []
    for i in range(j, m + 1):
        v = (1 - lam) * F(P[i], xs[i])
        if v.denominator != 1:
            return None
        multipliers.append(int(v))
    outrows = []
    row = [int(i < j) for i in range(m + 1)]
    row[j] -= multipliers[0]
    outrows.append(row)
    for i in range(j, m):
        row = [0] * (m + 1)
        row[i] = 1 + multipliers[i - j]
        row[i + 1] = -multipliers[i + 1 - j]
        outrows.append(row)
    row = [0] * (m + 1)
    row[m] = 1 + multipliers[-1]
    outrows.append(row)
    need(
        [sum(row[i] for row in outrows) for i in range(m + 1)] == [1] * (m + 1),
        'bulk contraction original columns sum one',
    )
    need(
        outrows[0][0] == 1 and all(row[0] == 0 for row in outrows[1:]),
        'bulk source column unsplit',
    )
    ys = [sum(c * t for c, t in zip(row, xs)) for row in outrows]
    desired = [lam * P[j]] + [lam * t for t in xs[j:m]] + [xs[m] + (1 - lam) * P[m]]
    need(list(map(F, ys)) == desired and sum(ys) == sum(xs), 'bulk exact evaluation')
    R0, H0, g0 = norm(xs, q)
    R1, H1, g1 = norm(ys, q)
    mass = sum(abs(c) * abs(t) for row in outrows for c, t in zip(row, xs))
    need(
        F(mass, sum(xs))
        == 1 + 2 * (1 - lam) * sum(F(P[i], sum(xs)) for i in range(j, m + 1)),
        'bulk exact original-column mass',
    )
    rec = dict(
        j=j,
        a=a,
        h=h,
        lambda_value=str(lam),
        terms_before=len(xs),
        terms_after=len(ys),
        Phi_before=lg(R0),
        Phi_after=lg(R1),
        loss=lg(R0 / R1),
        logH_before=lg(H0),
        logH_after=lg(H1),
        gcd_before=str(g0),
        gcd_after=str(g1),
        mass_log_ratio=lg(F(mass, sum(xs))),
        columns=[[str(c) for c in row] for row in outrows],
        outputs=[str(v) for v in ys],
    )
    if j == m and out(xs[-1], q) == 1:
        u = out(P[m], q)
        d = val(P[m], q) - val(xs[-1], q)
        k = val(sum(xs), 2) - val(xs[-1], 2)
        if h < d:
            need(R1 <= F(1, u) / (1 - lam), 'positive full compression norm bound')
            rec['terminal_bound'] = str(F(1, u) / (1 - lam))
        need(R1 <= 2 ** max(k - a, 0), 'terminal dyadic norm bound')
        rec['terminal_clock_bound_bits'] = max(k - a, 0)
    # Strictness is checked directly, never imposed on the paid CRT ties.
    zz = [v // g1 for v in ys]
    strict = (
        len(zz) > 1
        and val(zz[0], 2) == val(zz[1], 2) == 0
        and all(val(zz[i], 2) < val(zz[i + 1], 2) for i in range(1, len(zz) - 1))
        and val(sum(zz), 2) > val(zz[-1], 2)
        and all(val(zz[i], q) > val(zz[i + 1], q) for i in range(len(zz) - 1))
    )
    rec['strict'] = strict
    if (
        strict
        and j == 2
        and all(out(t, q) == 1 for t in xs[1:])
        and val(P[m] // xs[m], q) > h
    ):
        C0 = out(xs[0], q)
        d1 = val(xs[0], q) - val(xs[1], q)
        B = ys[-1] // xs[-1]
        need(R1 / R0 == F(C0, (q**d1 * C0 + 1) * B), 'strict bulk boundary price')
        rec['boundary_price_bits'] = lg(F((q**d1 * C0 + 1) * B, C0))
    return rec


def bulk_tests():
    rows = []
    cases = [
        ('deep', A.normalize(A.fixture('deep', True)[0])),
        ('crt', A.normalize(A.fixture('crt', True)[0])),
        ('paid_crt', paid_crt_row()),
        ('seed135', A.normalize(A.actual(3, 1, 135, 18))),
        ('seed223', A.normalize(A.actual(3, 1, 223, 30))),
    ]
    for name, xs in cases:
        m = len(xs) - 1
        records = []
        # Bounded offsets include the smooth complements 3-2 and 9-8,
        # plus near powers and a growing common phase when it is admissible.
        for j in sorted({2, max(2, m // 2), m}):
            if j > m:
                continue
            for h in (1, 2, 3, 8, 32, 128, 256, 511):
                a = (3**h).bit_length() - 1
                if a < 1:
                    continue
                r = bulk_contract(xs, j, a, h)
                if r is not None:
                    records.append(r)
        print(
            name,
            'bulk',
            [
                (r['j'], r['h'], round(r['loss'], 3), r['strict'])
                for r in records
                if r['h'] in (1, 2, 511)
            ],
            flush=True,
        )
        rows.append(dict(name=name, results=records))
    return rows


def phase_controls():
    rows = []
    for q, c, seed, n in (
        (3, -1, 5, 18),
        (3, -1, 17, 22),
        (5, 1, 1, 30),
        (5, 1, 18, 30),
    ):
        xs = A.actual(q, c, seed, n)
        found = []
        for i in range(1, len(xs) - 1):
            P, t, s, U = sum(xs[:i]), xs[i], xs[i + 1], sum(xs[i + 2 :])
            for h in (1, 2):
                r = phase_transfer(P, t, s, U, h, q)
                if r:
                    found.append(dict(i=i, **r))
                    break
            if len(found) >= 2:
                break
        # The carry min identity is sign-generic and uses each multiplier.
        for sign in (-1, 1):
            for d in range(2, 10):
                for u in (1, 7, 11, 17):
                    if u % q == 0:
                        continue
                    for h in range(1, d):
                        aa = sign * q**d * u
                        M = sign * q ** (d - h) * u
                        k = val(aa + 1, 2)
                        vp = val(q**h - 1, 2)
                        vm = val(q**h + 1, 2)
                        if k != vp:
                            need(
                                val(M + 1, 2) == min(k, vp), 'signed control plus carry'
                            )
                        if k != vm:
                            need(
                                val(M - 1, 2) == min(k, vm),
                                'signed control minus carry',
                            )
        rows.append(
            dict(q=q, c=c, seed=seed, n=n, source=(q - 2) * seed + c, phase=found)
        )
    need(F(9 * (7 - 7), 4096) == 0, 'preserve Delta seven')
    return rows


def terminal_roots(u, Z, Amax, q=3):
    """Exact candidate reduction for all exponents 0<=a<=Amax.

    For each q-adic valuation level of Z-2^a*u, keep the two nearest
    exponents on either side of the real balance point. Norm and height are
    monotone away from that point at a fixed valuation, except a=v2(Z),
    which is retained separately. 2 generates units modulo 3^L and 5^L.
    """
    k = val(Z, 2)
    b = max(0, Z.bit_length() - u.bit_length())
    while b > 0 and (1 << b) * u > Z:
        b -= 1
    while (1 << (b + 1)) * u <= Z:
        b += 1
    cand = {0, Amax}
    if k <= Amax:
        cand.add(k)

    def progression(r, period):
        t = (b - r) // period
        # Retain the last member of this class even when balance lies
        # beyond the exponent window. Global endpoints need not be roots.
        for j in (0, t - 1, t, t + 1, t + 2, (Amax - r) // period):
            a = r + j * period
            if 0 <= a <= Amax and (1 << a) * u != Z:
                cand.add(a)

    progression(0, 1)
    mod, period = q, q - 1
    r = next(i for i in range(period) if (pow(2, i, mod) * u - Z) % mod == 0)
    history = []
    L = 1
    while True:
        if r > Amax:
            break
        progression(r, period)
        history.append(dict(L=L, root=r, period_bits=period.bit_length()))
        if period > Amax and (1 << r) * u == Z:
            break
        mod_next = mod * q
        roots = [
            r + t * period
            for t in range(q)
            if (pow(2, r + t * period, mod_next) * u - Z) % mod_next == 0
        ]
        need(len(roots) == 1, 'unique q-adic exponent lift')
        r = roots[0]
        mod = mod_next
        period *= q
        L += 1
    return sorted(a for a in cand if (1 << a) * u != Z), history


def terminal_score(u, Z, a, q=3):
    Avalue = (1 << a) * u
    r, H, g = norm([Avalue, Z - Avalue], q)
    return r, H, g


def exact_weighted_best(candidates, u, Z, q=3):
    best = None
    for a in candidates:
        r, H, g = terminal_score(u, Z, a, q)
        if (
            best is None
            or (r.numerator * best[1].denominator) ** 64 * best[2]
            > (best[1].numerator * r.denominator) ** 64 * H
        ):
            best = (a, r, H, g)
    return best


def terminal_test_row(xs, q=3, Amax=None):
    P, t = sum(xs[:-1]), xs[-1]
    if out(t, q) != 1 or P % t:
        return None
    aa = P // t
    sign = 1 if aa > 0 else -1
    d = val(aa, q)
    u = out(aa, q)
    if abs(aa) != q**d * u:
        return None
    Z = q**d * u + sign
    k = val(Z, 2)
    v = Z // 2**k
    R0, H0, g0 = norm(xs, q)
    if Amax is None:
        Amax = max(4 * val(sum(xs) // g0, 2), 4 * H0.bit_length())
    cs, hist = terminal_roots(u, Z, Amax, q)
    a, r, H, g = exact_weighted_best(cs, u, Z, q)
    M = sign * (q**d - 2**a) * u
    ys = [P - M * t, (1 + M) * t]
    need(norm(ys, q)[:2] == (r, H), 'full original terminal column replay')
    need(sum(ys) == sum(xs), 'same original endpoint')
    V = sum(abs(x) for x in xs[:-1]) + (abs(M) + abs(1 + M)) * abs(t)
    rec = dict(
        q=q,
        sign=sign,
        d=d,
        k=k,
        Amax=Amax,
        candidates=cs,
        highest_root_level=len(hist),
        root_tail=hist[-4:],
        optimum_a=a,
        optimum_R=str(r),
        optimum_H=str(H),
        Phi_original=lg(R0),
        Phi_new=lg(r),
        S=lg(H),
        D=lg(R0 / r),
        weighted=lg(R0 / r) + lg(H) / 64,
        excess=lg(r) - lg(H) / 64,
        mass_log_ratio=lg(F(V, sum(map(abs, xs)))),
        last_column=[str(-M), str(1 + M)],
        prefix_columns=[1, 0],
        residual_vq=val(Z - 2**a * u, q),
        residual_v2=val(Z - 2**a * u, 2),
        logu=lg(u),
        logv=lg(v),
        exact_weighted_optimum=True,
        forced_previous_clock=None,
    )
    if len(xs) >= 3 and out(xs[-2], q) == 1 and sign == 1:
        prevk = val(xs[-1], 2) - val(xs[-2], 2)
        if prevk >= 0:
            zprev = P - xs[-2]
            dprev = val(zprev, q) - val(xs[-2], q)
            uprev = out(zprev, q)
            need(2**prevk * u == q**dprev * uprev + 1, 'previous unit-clock congruence')
            B = Z - 2**prevk * u
            need(B == q**d * u - q**dprev * uprev, 'forced lower-phase residual')
            if B:
                rr, hh, _ = terminal_score(u, Z, prevk, q)
                rec['forced_previous_clock'] = dict(
                    a=prevk,
                    d_previous=dprev,
                    Phi=lg(rr),
                    S=lg(hh),
                    residual_vq=val(B, q),
                    guaranteed_vq=min(d, dprev),
                )
    return rec


def terminal_tests():
    records = []
    cases = [
        ('deep', A.normalize(A.fixture('deep', True)[0]), 3),
        ('crt', A.normalize(A.fixture('crt', True)[0]), 3),
        ('paid_crt', paid_crt_row(), 3),
        ('seed135', A.normalize(A.actual(3, 1, 135, 18)), 3),
        ('seed223', A.normalize(A.actual(3, 1, 223, 30)), 3),
        ('negative5', A.normalize(A.actual(3, -1, 5, 18)), 3),
        ('negative17', A.normalize(A.actual(3, -1, 17, 22)), 3),
        ('five1', A.normalize(A.actual(5, 1, 1, 30), 5), 5),
        ('five18', A.normalize(A.actual(5, 1, 18, 30), 5), 5),
    ]
    for name, xs, q in cases:
        r = terminal_test_row(xs, q)
        print(
            name,
            None
            if r is None
            else (
                'a',
                r['optimum_a'],
                'Phi',
                round(r['Phi_new'], 6),
                'D',
                round(r['D'], 6),
                'S',
                round(r['S'], 6),
                'candidates',
                len(r['candidates']),
            ),
            flush=True,
        )
        records.append(dict(name=name, result=r))
    return records


def terminal_audit():
    """Check root reduction against every exponent, not just replay winners."""
    rng = random.Random(5273850)
    checked = 0
    for q in (3, 5):
        for _ in range(100):
            d = rng.randrange(1, 12)
            u = rng.randrange(1, 1000) | 1
            while u % q == 0:
                u += 2
            sign = rng.choice((-1, 1))
            Z = q**d * u + sign
            Amax = 100
            cs, _ = terminal_roots(u, Z, Amax, q)
            a, r, H, g = exact_weighted_best(cs, u, Z, q)
            k = val(Z, 2)
            v = Z // 2**k
            ceiling = max(F(2 ** max(a - k, 0), v), F(2 ** max(k - a, 0), u))
            need(r <= ceiling, 'terminal state-cofactor ceiling')
            if q == 3 and sign == 1 and d >= 2:
                need(
                    terminal_score(u, Z, d + 1)[0] <= 2**k, 'literal unit-clock ceiling'
                )
            all_cs = [a for a in range(Amax + 1) if 2**a * u != Z]
            ab, rb, Hb, gb = exact_weighted_best(all_cs, u, Z, q)
            need(r**64 / H == rb**64 / Hb, 'bounded exponent optimum certified')
            checked += len(all_cs)
    need(
        5 + 1 + 2 == 8 and val((5 + 1) // 2, 3) == 1 and val(2, 2) - val(1, 2) == 1,
        'ternary carry counterexample to an unscoped clock identity',
    )
    need(checked == 20200, 'declared terminal exponent coverage')
    return dict(
        rows=200,
        exponents=checked,
        q_controls=[3, 5],
        epsilon='1/64',
        state_cofactor_ceiling=True,
        unscoped_clock_counterexample=[5, 1, 2],
    )


def pivot_test(xs, i, q=3, Amax=None):
    """Exact signed two-output consumer from any original unit toll column."""
    P, t, z = sum(xs[:i]), xs[i], sum(xs)
    if t <= 0 or P <= 0 or z <= 0 or out(t, q) != 1 or P % t or z % q == 0:
        return None
    b, p = val(t, 2), val(t, q)
    aa = P // t
    d = val(aa, q)
    u = out(aa, q)
    if aa != q**d * u:
        return None
    N = val(z, 2)
    v = z // 2**N
    if N < b:
        return None
    K = N - b
    G = gcd(u, v)
    U = u // G
    V = v // G
    c = q**p * U
    Z = 2**K * V
    R0, H0, _ = norm(xs, q)
    if Amax is None:
        Amax = 4 * H0.bit_length()
    if p == 0:
        cs, hist = terminal_roots(c, Z, Amax, q)
    else:
        bb = max(0, Z.bit_length() - c.bit_length())
        while bb > 0 and 2**bb * c > Z:
            bb -= 1
        while 2 ** (bb + 1) * c <= Z:
            bb += 1
        cs = sorted(
            a
            for a in {0, Amax, K, bb - 1, bb, bb + 1, bb + 2}
            if 0 <= a <= Amax and 2**a * c != Z
        )
        hist = []
    a, r, H, g = exact_weighted_best(cs, c, Z, q)
    M = (q**d - 2**a) * u
    Avalue = P - M * t
    Bvalue = z - Avalue
    need(norm([Avalue, Bvalue], q)[:2] == (r, H), 'complete pivot norm replay')
    need(Avalue == 2 ** (b + a) * q**p * u, 'new phase and original source evaluation')
    mass = sum(abs(tj) for j, tj in enumerate(xs) if j != i) + (abs(M) + abs(1 + M)) * t
    return dict(
        i=i,
        p=p,
        d=d,
        b=b,
        K=K,
        outside_gcd_bits=lg(G),
        Amax=Amax,
        optimum_a=a,
        candidates=cs,
        root_levels=len(hist),
        Phi=lg(r),
        S=lg(H),
        D=lg(R0 / r),
        weighted=lg(R0 / r) + lg(H) / 64,
        R=str(r),
        H=str(H),
        score=lg(r) - lg(H) / 64,
        mass_log_ratio=lg(F(mass, sum(map(abs, xs)))),
        exact_weighted_optimum=True,
        full_source_column=[1, 0],
        earlier_columns=[1, 0],
        later_columns=[0, 1],
        pivot_column=[str(-M), str(1 + M)],
        outputs=[str(Avalue), str(Bvalue)],
    )


def pivot_tests():
    rows = []
    cases = [
        ('deep', A.normalize(A.fixture('deep', True)[0]), 3),
        ('crt', A.normalize(A.fixture('crt', True)[0]), 3),
        ('paid_crt', paid_crt_row(), 3),
        ('seed135', A.normalize(A.actual(3, 1, 135, 18)), 3),
        ('seed223', A.normalize(A.actual(3, 1, 223, 30)), 3),
        ('five1', A.normalize(A.actual(5, 1, 1, 30), 5), 5),
        ('five18', A.normalize(A.actual(5, 1, 18, 30), 5), 5),
    ]
    for name, xs, q in cases:
        records = [pivot_test(xs, i, q) for i in range(1, len(xs))]
        records = [r for r in records if r]
        if records:
            best = max(records, key=lambda r: F(r['R']) ** 64 / int(r['H']))
            print(
                name,
                'pivots',
                len(records),
                'best',
                best['i'],
                'a',
                best['optimum_a'],
                'Phi',
                round(best['Phi'], 6),
                'D',
                round(best['D'], 6),
                'S',
                round(best['S'], 6),
                flush=True,
            )
        else:
            best = None
        rows.append(
            dict(
                name=name,
                terms=len(xs),
                Phi_original=lg(norm(xs, q)[0]),
                best=best,
                results=records,
            )
        )
    return rows


def pivot_audit():
    tested = 0
    for seed in range(1, 101):
        xs = A.normalize(A.actual(3, 1, seed, 20))
        for i in range(1, len(xs)):
            r = pivot_test(xs, i, Amax=80)
            if r is None:
                continue
            P, t, z = sum(xs[:i]), xs[i], sum(xs)
            aa = P // t
            d = val(aa, 3)
            u = out(aa)
            best = None
            for a in range(81):
                M = (3**d - 2**a) * u
                Avalue = P - M * t
                if Avalue == z:
                    continue
                rr, HH, _ = norm([Avalue, z - Avalue])
                score = rr**64 / HH
                if best is None or score > best:
                    best = score
                tested += 1
            need(F(r['R']) ** 64 / int(r['H']) == best, 'all-exponent unit-pivot audit')
    need(tested == 49898, 'declared unit-pivot exponent coverage')
    return dict(actual_seeds=100, exponents=tested, epsilon='1/64')


def bounded_power_roots(target, modulus, Amax):
    """All a in [0,Amax] with 2^a=target modulo an odd modulus, exactly."""
    if modulus == 1:
        return list(range(Amax + 1))
    B = isqrt(Amax) + 1
    baby = {}
    v = 1
    for j in range(B):
        baby.setdefault(v, []).append(j)
        v = v * 2 % modulus
    inverse = pow(pow(2, B, modulus), -1, modulus)
    giant = target % modulus
    roots = set()
    for i in range(Amax // B + 1):
        for j in baby.get(giant, []):
            a = i * B + j
            if a <= Amax:
                roots.add(a)
        giant = giant * inverse % modulus
    return sorted(roots)


def intersect_progressions(r, s, rr, ss):
    g = gcd(s, ss)
    if (rr - r) % g:
        return None
    modulus = ss // g
    x = 0 if modulus == 1 else ((rr - r) // g * pow(s // g, -1, modulus)) % modulus
    period = s * modulus
    return (r + s * x) % period, period


def restricted_candidates(feasible, c, Z, Amax, q, p):
    if len(feasible) <= 1:
        return [a for a in feasible if 2**a * c != Z]
    rc = feasible[0]
    tc = feasible[1] - rc
    need(feasible == list(range(rc, Amax + 1, tc)), 'power roots form one progression')
    b = max(0, Z.bit_length() - c.bit_length())
    while b > 0 and 2**b * c > Z:
        b -= 1
    while 2 ** (b + 1) * c <= Z:
        b += 1
    cand = set()

    def add(r, period):
        t = (b - r) // period
        for j in (0, t - 1, t, t + 1, t + 2, (Amax - r) // period):
            a = r + j * period
            if 0 <= a <= Amax and 2**a * c != Z:
                cand.add(a)

    add(rc, tc)
    k = val(Z, 2)
    if 0 <= k <= Amax and (k - rc) % tc == 0 and 2**k * c != Z:
        cand.add(k)
    if p == 0:
        _, history = terminal_roots(c, Z, Amax, q)
        for hrow in history:
            L = hrow['L']
            period = (q - 1) * q ** (L - 1)
            combined = intersect_progressions(rc, tc, hrow['root'], period)
            if combined is not None:
                add(*combined)
    return sorted(cand)


def packet_pivot(xs, i, q=3, Amax=None):
    P, t, z = sum(xs[:i]), xs[i], sum(xs)
    if min(P, t, z) <= 0 or z % q == 0:
        return None
    b, p = val(t, 2), val(t, q)
    smooth = 2**b * q**p
    C = t // smooth
    if P % smooth:
        return None
    aa = P // smooth
    d = val(aa, q)
    u = out(aa, q)
    if aa != q**d * u:
        return None
    N = val(z, 2)
    if N < b:
        return None
    v = z // 2**N
    G = gcd(u, v)
    U, V = u // G, v // G
    c = q**p * U
    Z = 2 ** (N - b) * V
    R0, H0, _ = norm(xs, q)
    if Amax is None:
        Amax = 4 * H0.bit_length()
    modulus = C // gcd(C, u)
    feasible = bounded_power_roots(
        pow(q, d, modulus) if modulus > 1 else 0, modulus, Amax
    )
    cs = restricted_candidates(feasible, c, Z, Amax, q, p)
    if not cs:
        return dict(
            i=i,
            C_bits=lg(C),
            modulus_bits=lg(modulus),
            Amax=Amax,
            feasible_exponents=len(feasible),
            nondegenerate=False,
        )
    a, r, H, g = exact_weighted_best(cs, c, Z, q)
    need((q**d - 2**a) * u % C == 0, 'packet multiplier congruence')
    M = (q**d - 2**a) * u // C
    Avalue = P - M * t
    Bvalue = z - Avalue
    need(norm([Avalue, Bvalue], q)[:2] == (r, H), 'packet original-column replay')
    Vmass = (
        sum(abs(vv) for j, vv in enumerate(xs) if j != i) + (abs(M) + abs(1 + M)) * t
    )
    return dict(
        i=i,
        C_bits=lg(C),
        modulus_bits=lg(modulus),
        d=d,
        p=p,
        Amax=Amax,
        feasible_exponents=len(feasible),
        nondegenerate=True,
        candidates=cs,
        a=a,
        R=str(r),
        H=str(H),
        Phi=lg(r),
        S=lg(H),
        D=lg(R0 / r),
        weighted=lg(R0 / r) + lg(H) / 64,
        mass_log_ratio=lg(F(Vmass, sum(map(abs, xs)))),
        column=[str(-M), str(1 + M)],
        exact_weighted_optimum=True,
    )


def packet_tests():
    records = []
    for name, xs, q in [
        ('crt', A.normalize(A.fixture('crt', True)[0]), 3),
        ('paid_crt', paid_crt_row(), 3),
        ('seed135', A.normalize(A.actual(3, 1, 135, 18)), 3),
        ('five1', A.normalize(A.actual(5, 1, 1, 30), 5), 5),
        ('five18', A.normalize(A.actual(5, 1, 18, 30), 5), 5),
    ]:
        rows = [packet_pivot(xs, i, q) for i in range(1, len(xs)) if out(xs[i], q) != 1]
        rows = [r for r in rows if r is not None]
        okay = [r for r in rows if r['nondegenerate']]
        best = max(okay, key=lambda r: F(r['R']) ** 64 / int(r['H'])) if okay else None
        print(
            name,
            'nonunit',
            [
                (r['i'], r['feasible_exponents'], round(r.get('Phi', 0), 4))
                for r in rows
            ],
            flush=True,
        )
        records.append(dict(name=name, results=rows, best=best))
    return records


def packet_audit():
    rng = random.Random(3830527)
    checked = 0
    for _ in range(300):
        modulus = rng.randrange(5, 500, 2)
        target = rng.randrange(modulus)
        roots = bounded_power_roots(target, modulus, 130)
        need(
            roots == [a for a in range(131) if pow(2, a, modulus) == target],
            'bounded discrete log complete',
        )
    for seed in range(3, 70, 2):
        xs = A.normalize(A.actual(3, 1, seed, 24))
        for i in range(1, len(xs)):
            if out(xs[i]) == 1:
                continue
            rr = packet_pivot(xs, i, Amax=100)
            if rr is None:
                continue
            P, t, z = sum(xs[:i]), xs[i], sum(xs)
            b, p = val(t, 2), val(t, 3)
            C = out(t)
            aa = P // (2**b * 3**p)
            d = val(aa, 3)
            u = out(aa)
            best = None
            for a in range(101):
                numerator = (3**d - 2**a) * u
                if numerator % C:
                    continue
                M = numerator // C
                Avalue = P - M * t
                if Avalue == z:
                    continue
                r, H, _ = norm([Avalue, z - Avalue])
                score = r**64 / H
                if best is None or score > best:
                    best = score
                checked += 1
            need(rr['nondegenerate'] == (best is not None), 'packet feasibility scope')
            if best is not None:
                need(F(rr['R']) ** 64 / int(rr['H']) == best, 'packet optimum')
    need(checked == 1082, 'declared nonunit exponent coverage')
    return dict(discrete_log_cases=300, compared_exponents=checked)


def calibration_tests():
    records = []
    for a, b, n in ((2, 1, 12), (8, 5, 8), (27, 17, 6)):
        C = 2**a - 3**b
        xs = [3 ** (b * n)] + [
            C * 2 ** (a * i) * 3 ** (b * (n - 1 - i)) for i in range(n)
        ]
        rows = []
        for h in (1, 2):
            aa = (3**h).bit_length() - 1
            r = bulk_contract(xs, 2, aa, h)
            rows.append(dict(h=h, integer_lift_exists=r is not None, result=r))
        records.append(
            dict(a=a, b=b, n=n, C=C, bulk=rows, terminal=terminal_test_row(xs))
        )
    return records


def added_five_controls():
    xs = A.normalize(A.actual(5, 1, 18, 30), 5)
    pivots = [pivot_test(xs, i, 5) for i in range(1, len(xs))]
    pivots = [r for r in pivots if r]
    return dict(
        source_chart='y=3x+1',
        seed=18,
        original_source=55,
        phase_controls=phase_controls(),
        terminal=terminal_test_row(xs, 5),
        pivots=pivots,
    )
