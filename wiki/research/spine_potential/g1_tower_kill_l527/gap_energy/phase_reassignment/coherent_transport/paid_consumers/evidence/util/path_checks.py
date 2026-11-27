"""Exact off-path elimination, paid local splits, and tree entropy.

Finite controls, never a cofinal orbit assertion.  No source or column is
replaced.  The epsilon=0 path optima are exact rational comparisons; positive
epsilon choices are explicitly numerical candidates, with exact replay.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import gcd, log2
from pathlib import Path
import random
import sys

sys.set_int_max_str_digits(0)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import subtotal_checks as A

out, val, norm, need = A.out, A.val, A.norm, A.need


def lg(x):
    return log2(x.numerator) - log2(x.denominator) if isinstance(x, F) else log2(x)


def path_opt(xs, q=3, eps=0.0, subsets=False):
    """Maximize sum(Phi_v-eps log H_v) along the source path.

    Every off-path subtree is evaluated exactly and eliminated, not bounded
    by zero.  Return exact R and height products for the chosen path.
    """
    n = len(xs)
    pref = [0]
    for x in xs:
        pref.append(pref[-1] + x)
    if subsets:
        full = (1 << n) - 1

        @lru_cache(None)
        def total(s):
            return sum(x for i, x in enumerate(xs) if (s >> i) & 1)

        def smaller(s):
            a = (s - 1) & s
            while a:
                if a & 1:
                    yield a
                a = (a - 1) & s
    else:
        full = n
        total = lambda s: pref[s]
        smaller = lambda s: range(1, s)

    @lru_cache(None)
    def solve(s):
        if s == 1:
            return F(1), 1, (1,)
        best = None
        for a in smaller(s):
            rp, hp, cuts = solve(a)
            R, H, _ = norm([total(a), total(s) - total(a)], q)
            cand = (rp * R, hp * H, cuts + (s,))
            if best is None:
                best = cand
            elif eps == 0:
                if cand[0] > best[0] or (cand[0] == best[0] and cand[1] < best[1]):
                    best = cand
            elif lg(cand[0]) - eps * lg(cand[1]) > lg(best[0]) - eps * lg(best[1]):
                best = cand
        return best

    rp, hp, cuts = solve(full)
    R0, H0, g0 = norm(xs, q)
    return dict(
        Phi=lg(R0),
        D=lg(R0 / rp),
        S=lg(hp),
        cuts=list(cuts),
        relations=len(cuts) - 1,
        Phi_path=lg(rp),
        N=val(sum(xs), 2),
        weighted=lg(R0 / rp) + eps * lg(hp),
        logH=lg(H0),
        exact_optimum=eps == 0,
        epsilon=eps,
        external_gcd=g0,
    )


def signed_local(P, t, M, q=3):
    """Replace P+t by P+Mt+(1-M)t with the split fully charged.

    All three new comparison relations are retained, including the signed
    recombination.  This is an identity at one original column.
    """
    if M in (0, 1):
        return None
    X, Y = P + M * t, P + t
    if X == 0 or Y == 0:
        return None
    rels = [(M * t, (1 - M) * t), (P, M * t), (X, (1 - M) * t)]
    Rold, Hold, _ = norm([P, t], q)
    prod, hp = F(1), 1
    for rel in rels:
        R, H, _ = norm(rel, q)
        prod *= R
        hp *= H
    need(sum(rels[0]) == t and sum(rels[-1]) == Y, 'paid split support')
    return dict(
        gain=lg(prod / Rold),
        height_increase=lg(F(hp, Hold)),
        ratio=str(prod / Rold),
        multiplier=M,
        M_out_bits=lg(out(M, q)),
        Mm1_out_bits=lg(out(M - 1, q)),
        multiplier_height=lg(max(abs(M), abs(M - 1))),
        expanded_mass_factor=abs(M) + abs(1 - M),
        refunded=lg(out(gcd(P, M * t), q)),
        old_refund=lg(out(gcd(P, t), q)),
        local_relations=[[str(a), str(b)] for a, b in rels],
    )


def local_formula(P, t, M):
    """Exact ratio formula for P,t>0, integer M>=2."""
    g = gcd(P, t)
    a, b = P // g, t // g
    d = gcd(a, M)
    e = gcd(a + b, M - 1)
    X = a + M * b
    R = F(
        M * X * X * out(d) ** 3 * out(e) ** 3,
        d * e * (a + b) * out(M) ** 2 * out(M - 1) ** 2 * out(b) * out(X) ** 2,
    )
    need(str(R) == signed_local(P, t, M)['ratio'], 'local exact formula')
    return R


def fixtures():
    rows = []
    for name in ('deep', 'crt'):
        for complete in (False, True):
            xs0, _, _ = A.fixture(name, complete)
            xs = A.normalize(xs0)
            old = A.ledger(xs, A.interval_opt(xs))
            rec = dict(
                name=name,
                complete=complete,
                m=len(xs) - 1,
                old=dict(J=old['J'], S=old['S']),
            )
            rec['sharp'] = [path_opt(xs, eps=e) for e in (0.0, 1 / 64, 1 / 16)]
            if len(xs) <= 12:
                rec['all_subsets'] = path_opt(xs, subsets=True)
            local = []
            P = xs[0]
            for t in xs[1:]:
                uk = out(P)
                M = uk // gcd(uk, out(t))
                if M > 1:
                    r = signed_local(P, t, M)
                    local_formula(P, t, M)
                    local.append(
                        dict(
                            gain=r['gain'],
                            height_increase=r['height_increase'],
                            M_bits=log2(M),
                        )
                    )
                P += t
            rec['one_column_refunds'] = local
            rows.append(rec)
            print(name, complete, rec['sharp'][0], flush=True)
    return rows


def local_search():
    found, checked = [], 0
    for a in range(1, 65):
        for b in range(1, 33):
            if gcd(a, b) != 1:
                continue
            for M in (2, 3, 4, 5, 7, 9, 16, 25, out(a)):
                if M < 2:
                    continue
                R = local_formula(a, b, M)
                checked += 1
                if R > 1 and out(a) > 1 and M % out(a) == 0:
                    found.append(dict(P=a, t=b, **signed_local(a, b, M)))
    found.sort(key=lambda r: -r['gain'])
    strict = [27, 33, 4]
    need(A.normalize(strict) == strict, 'strict source-one witness')
    witness = signed_local(60, 4, 5)
    need(witness['ratio'] == '5/4', 'exact refund improvement')
    actual = []
    for seed in range(3, 601, 2):
        xs = A.normalize(A.actual(3, 1, seed, 30))
        P = xs[0]
        for i, t in enumerate(xs[1:], 1):
            M = out(P) // gcd(out(P), out(t))
            if M > 1:
                r = signed_local(P, t, M)
                if r and F(r['ratio']) > 1:
                    actual.append(dict(seed=seed, n=30, k=i, P=str(P), t=str(t), **r))
            P += t
    actual.sort(key=lambda r: -r['gain'])
    return dict(
        checked=checked,
        improving=len(found),
        best=found[:5],
        strict_witness=dict(xs=strict, **witness),
        actual_improving=len(actual),
        actual_best=actual[:5],
    )


def census():
    rng = random.Random(5273830)
    answer = []
    for seed, steps in [(27, 100), (703, 100), (837799, 160), (1117, 100)] + [
        (rng.randrange(1 << 35, 1 << 36) | 1, 160) for _ in range(12)
    ]:
        xs = A.normalize(A.actual(3, 1, seed, steps))
        old = A.ledger(xs, A.interval_opt(xs))
        # Matched internal mass reconstructed, not inferred from J.
        Gamma = 0.0

        def walk(t, sib=None):
            nonlocal Gamma
            if isinstance(t, int):
                return
            if sib is not None:
                Gamma += log2(
                    gcd(
                        out(sum(xs[i] for i in A.leaves(t))),
                        out(sum(xs[i] for i in A.leaves(sib))),
                    )
                )
            walk(t[0], t[1])
            walk(t[1], t[0])

        walk(A.interval_opt(xs))
        r = dict(
            seed=seed,
            steps=steps,
            m=len(xs) - 1,
            old_J=old['J'],
            Gamma=Gamma,
            L_match=old['L_match'],
            sharp=path_opt(xs),
            weighted=path_opt(xs, eps=1 / 64),
        )
        if len(xs) <= 11:
            r['subsets'] = path_opt(xs, subsets=True)
        answer.append(r)
        print(
            seed,
            'm',
            len(xs) - 1,
            'Gamma',
            round(Gamma, 3),
            'sharp',
            round(r['sharp']['D'], 3),
            flush=True,
        )
    return answer


def entropy():
    """Internal-key coding counterexample and correct general entropy floor."""
    rows = []
    for L in (2, 4, 8, 16, 32, 64, 128, 256):
        # Perfect binary tree of toll boundaries at levels 0..L-1.  Each
        # boundary at level d carries integer mass 2**(L-1-d); mass per level
        # is exactly 2**(L-1).  Cost counts each containing internal interval.
        E = L * 2 ** (L - 1)
        cost = F(L + 1, 2)
        H = F(L - 1, 2) + log2(L)
        rows.append(
            dict(
                levels=L,
                mean_cost=float(cost),
                entropy=float(H),
                deficit=float(H - cost),
                total_mass_bits=log2(E),
                geometric_entropy_bound=float(cost)
                + log2(float(cost))
                + log2(2.718281828459045)
                - 1,
            )
        )
    return rows


def entropy_rows():
    """Explicit positive strict rows refuting the uniform constant-loss floor.

    The source varies: this is not a counterexample on a fixed-source H1
    orbit.  Huge states make every nonempty cut set costlier than the empty
    one.  The only combinatorial defect used is internal-node coding.
    """
    answer = []
    for L in (2, 4, 8):
        m = 2**L
        es = {}

        def assign(i, j, depth):
            if j - i == 1:
                return
            k = (i + j) // 2
            es[k] = 2 ** (L - 1 - depth)
            assign(i, k, depth + 1)
            assign(k, j, depth + 1)

        assign(0, m, 0)
        E = sum(es.values())
        need(E == L * 2 ** (L - 1), 'boundary mass')
        phases = [sum(es[k] for k in range(i + 1, m)) for i in range(m)]
        p0 = phases[0] + 1
        ts = [2**i * 3 ** phases[i] for i in range(m)]
        N = m
        modulus = 2 ** (N + 1)
        residue = ((2**N - sum(ts)) * pow(3**p0, -1, modulus)) % modulus
        threshold = E * L * L + m + 10
        C0 = (1 << threshold) + residue
        while C0 % 3 == 0:
            C0 += modulus
        xs = [3**p0 * C0] + ts
        need(gcd(*xs) == 1 and val(sum(xs), 2) == N, 'primitive strict endpoint')
        need(
            all(val(xs[i], 3) > val(xs[i + 1], 3) for i in range(len(xs) - 1)),
            'strict phase',
        )
        P = xs[0]
        for x in xs[1:-1]:
            P += x
            need(out(P) > (1 << (E * L * L)), 'all proper cut states expensive')
        total_span = 0

        def span(i, j):
            nonlocal total_span
            if j - i == 1:
                return
            total_span += phases[i] - phases[j - 1]
            k = (i + j) // 2
            span(i, k)
            span(k, j)

        span(0, m)
        need(total_span == E * (L + 1) // 2, 'explicit interval tree cost')
        H = (L - 1) / 2 + log2(L)
        # For L=8, c1=c2=1 already fails; parametric proof in attack.md
        # makes the excess log2(L)-1-c1 unbounded for arbitrary constants.
        answer.append(
            dict(
                levels=L,
                tolls=m,
                E=E,
                N=N,
                source_bits=C0.bit_length(),
                entropy=H,
                span_mean=total_span / E,
                entropy_deficit=H - total_span / E,
                off_cost=log2(3) * total_span,
                proposed_c1_c2_one=log2(3) * E * (H - 1) - m,
                every_nonempty_cut_lower_bits=E * L * L,
            )
        )
    return answer


def circuit(xs, k=None, M=None, q=3):
    """Primitive external flow, all internal edges and all split relations."""
    g0 = gcd(*xs)
    xs = [x // g0 for x in xs]
    rels = []
    internal = []
    P = xs[0]
    for i, t in enumerate(xs[1:], 1):
        if i == k:
            a, b = M * t, (1 - M) * t
            X = P + a
            need(a and b and X, 'nonzero split circuit')
            rels.extend([(a, b), (P, a), (X, b)])
            internal.extend([a, b, X])
        else:
            rels.append((P, t))
        P += t
        if i < len(xs) - 1:
            internal.append(P)
    R0, H0, _ = norm(xs, q)
    prod, hp, Gout = F(1), 1, 1
    for rel in rels:
        R, H, g = norm(rel, q)
        prod *= R
        hp *= H
        Gout *= out(g, q)
    Iout = 1
    for e in internal:
        Iout *= out(e, q)
    D = R0 / prod
    Q = F(Iout**2, Gout**3)
    need(D * hp == H0 * Q, 'signed trivalent circuit identity')
    need(3 * len(rels) == len(xs) + 1 + 2 * len(internal), 'every incidence retained')
    # Check the level-set conservation directly for a bounded exact scope.
    boundary = xs + [-sum(xs)]
    for p in (5, 7, 11, 13, 17, 19):
        mx = max(val(abs(x), p) for x in internal + boundary)
        for a in range(1, mx + 1):
            pa = p**a
            Ei = sum(x % pa == 0 for x in internal)
            Eb = sum(x % pa == 0 for x in boundary)
            v1 = v3 = 0
            for aa, bb in rels:
                d = sum(x % pa == 0 for x in (aa, bb, -aa - bb))
                need(d != 2, 'nonarchimedean incidence constraint')
                v1 += d == 1
                v3 += d == 3
            need(2 * Ei - 3 * v3 == v1 - Eb, 'prime level conservation')
    return dict(
        D=lg(D),
        S=lg(hp),
        Q=lg(Q),
        Phi=lg(R0),
        logH=lg(H0),
        nodes=len(rels),
        internal_edges=len(internal),
        source_unsplit=True,
        expanded_mass=str(
            sum(abs(x) for x in xs)
            + (0 if k is None else (abs(M) + abs(1 - M) - 1) * abs(xs[k]))
        ),
    )


def circuits():
    answer = []
    for xs, k, M, q in (
        ([27, 33, 4], 2, 5, 3),
        ([81, -9, -8], 1, 3, 3),
        ([5, 1, 2], 2, 5, 5),
        ([9, 3, 4], 2, 7, 3),
    ):
        answer.append(
            dict(
                xs=xs,
                k=k,
                M=M,
                q=q,
                before=circuit(xs, q=q),
                after=circuit(xs, k, M, q),
            )
        )
    rng = random.Random(14523842)
    checked = 0
    for _ in range(600):
        xs = [rng.randint(1, 100) for _ in range(rng.randint(2, 8))]
        k = rng.randrange(1, len(xs))
        M = rng.choice([-7, -3, -1, 2, 3, 5, 9])
        if sum(xs[:k]) + M * xs[k] == 0:
            continue
        circuit(xs, k, M)
        checked += 1
    return dict(examples=answer, random_circuits_checked=checked)


def bypass():
    """Test full matching and the next power-of-two subtotal repair."""
    count = 0
    for d in range(1, 18):
        K = 3**d + 1
        s = val(K, 2)
        for u in range(5, 300, 2):
            if gcd(u, 6) > 1:
                continue
            e = gcd(K, u - 1)
            ratio = local_formula(3**d * u, 1, u)
            explicit = F(
                u * 2 ** (2 * s - val(e, 2)), (3**d * u + 1) * out((u - 1) // e) ** 2
            )
            need(ratio == explicit, 'unit-toll full-match formula')
            need(ratio < F(2 ** (2 * s), 3**d), 'full-match phase loss')
            if d >= 2:
                need(ratio < 1, 'deep full-match never improves')
            count += 1
    recs = []
    for name in ('deep', 'crt'):
        xs = A.normalize(A.fixture(name, True)[0])
        P = xs[0]
        for i, t in enumerate(xs[1:], 1):
            g = gcd(P, t)
            a, b = P // g, t // g
            d = val(a, 3)
            u = out(a)
            if b == 1 and a == 3**d * u:
                first = (3**d).bit_length()
                best = None
                for h in range(first, first + 12):
                    L = 2**h - 3**d
                    M = u * L
                    if M < 2:
                        continue
                    rr = signed_local(a, 1, M)
                    rr = {
                        key: rr[key]
                        for key in (
                            'gain',
                            'height_increase',
                            'multiplier_height',
                            'Mm1_out_bits',
                        )
                    }
                    rr.update(h=h, L_bits=log2(L))
                    if best is None or rr['gain'] > best['gain']:
                        best = rr
                recs.append(dict(name=name, k=i, d=d, best=best))
            P += t
    # Same operation can improve beyond depth one; thus the full-match bound
    # is not promoted to a prohibition of all full-refund multiples.
    r = local_formula(9 * 625, 1, 7 * 625)
    need(r == F(40000, 19691) and r > 1, 'broader d=2 repair succeeds finitely')
    smooth = []
    for d in range(2, 21):
        first = (3**d).bit_length()
        best = None
        for h in range(first, first + 4):
            L = 2**h - 3**d
            for v in range(1, 65):
                w = 2**v
                for c in range(65):
                    if (w + 1) % L == 0:
                        u = (w + 1) // L
                        if u > 1 and gcd(u, 6) == 1:
                            rr = local_formula(3**d * u, 1, u * L)
                            if rr > 1 and (best is None or rr > F(best['ratio'])):
                                best = dict(
                                    d=d,
                                    h=h,
                                    v=v,
                                    c=c,
                                    u=str(u),
                                    L=str(L),
                                    ratio=str(rr),
                                    gain=lg(rr),
                                    state_bits=log2(u),
                                )
                    w *= 3
        smooth.append(dict(d=d, best=best))
    return dict(
        unit_checks=count,
        fixture_power_two_tests=recs,
        smooth_residual_search=smooth,
        broader_witness=dict(d=2, u=625, L=7, M=4375, **signed_local(5625, 1, 4375)),
    )


def paidcrt():
    import transport_checks as tc

    ar = tc.a.fixture_module.module(
        'attack_crt_raw', tc.a.fixture_module.PHASE / 'evidence/arithmetic.py'
    )
    first = ar.fixture('crt')[0]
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
    xs0, _, _ = A.fixture('crt', True)
    fac = xs0[1] // (first['toll'] * 3 ** first['d'])
    xs = [xs0[0]] + [fac * t for t in letters] + xs0[2:]
    g = gcd(*xs)
    xs = [x // g for x in xs]
    return dict(
        terms=len(xs),
        Phi=lg(norm(xs)[0]),
        sharp=[path_opt(xs, eps=e) for e in (0.0, 1 / 64, 1 / 16)],
    )


def controls():
    rs = []
    for q, c, seed, n in ((3, -1, 5, 6), (3, -1, 17, 22), (5, 1, 1, 30), (3, 1, 7, 30)):
        xs = A.normalize(A.actual(q, c, seed, n), q)
        # Path construction and full primitive norms are sign-generic.
        # Positive-tree elimination is not claimed for the negative rows.
        r = dict(
            q=q,
            c=c,
            seed=seed,
            n=n,
            xs=[str(x) for x in xs],
            direct=A.p.prefix_ledger(xs, q),
        )
        if all(x > 0 for x in xs):
            r['sharp'] = path_opt(xs, q)
        r['paid_circuit'] = circuit(xs, 1, 3, q)
        rs.append(r)
    need(F(9 * (7 - 7), 4096) == 0, 'Delta root seven')
    return rs


def path_audit():
    checked = 0
    for seed in range(1, 301):
        xs = A.normalize(A.actual(3, 1, seed, 30))
        if len(xs) < 2:
            continue
        pref = [0]
        for x in xs:
            pref.append(pref[-1] + x)
        n = len(xs)
        for i in range(1, n):
            for j in range(i + 1, n + 1):
                Pi, Pj = pref[i], pref[j]
                bi, bj = val(Pi, 2), val(Pj, 2)
                pi, pj = val(Pi, 3), val(Pj, 3)
                ui, uj = out(Pi), out(Pj)
                c = (Pj - Pi) // (2**bi * 3**pj)
                need(c == out(Pj - Pi), 'interval coefficient')
                g = gcd(ui, uj)
                R = F(2 ** (bj - bi) * g * g, ui * c)
                H = 2 ** (bj - bi) * uj // g
                r, h, _ = norm([Pi, Pj - Pi])
                need((R, H) == (r, h), 'sharp path node formula')
                need(pi > pj and bj > bi, 'path phase and clock')
                checked += 1
    # Every original-column refund is a signed coefficient-vector identity.
    # Its expanded absolute mass is weighted by the original column value,
    # distinct from the sum of logarithms of its integer multipliers.
    mass = []
    for name in ('deep', 'crt'):
        xs = A.normalize(A.fixture(name, True)[0])
        z = sum(xs)
        P = xs[0]
        extra = 0
        mult_height = 0.0
        bound = F(0)
        units = 0
        for t in xs[1:]:
            g = gcd(P, t)
            a, b = P // g, t // g
            d = val(a, 3)
            u = out(a)
            if b == 1 and a == 3**d * u and u > 1:
                extra += 2 * (u - 1) * t
                mult_height += log2(u)
                bound += F(2, 3**d)
                units += 1
            P += t
        need(F(extra, z) <= bound, 'weighted mass of full refunds')
        theta = F(extra, z)
        f = theta.numerator.bit_length() - theta.denominator.bit_length()
        while F(2) ** f > theta:
            f -= 1
        while F(2) ** (f + 1) <= theta:
            f += 1
        need(
            F(2) ** f <= theta < F(2) ** (f + 1),
            'exact expanded mass increment bracket',
        )
        mass.append(
            dict(
                name=name,
                unit_refunds=units,
                sum_multiplier_heights=mult_height,
                log2_relative_mass_increment=lg(F(extra, z)),
                log2_mass_bound_increment=lg(bound),
                expanded_mass_strictly_exceeds_original=extra > 0,
                relative_increment_lower_power_two=f,
                relative_increment_upper_power_two=f + 1,
            )
        )
    return dict(node_formulas_checked=checked, weighted_mass=mass)


def subset_search():
    found = []
    checked = 0
    for seed in range(1, 151):
        xs = A.normalize(A.actual(3, 1, seed, 18))
        if not 3 <= len(xs) <= 10:
            continue
        pth = path_opt(xs)
        sub = path_opt(xs, subsets=True)
        checked += 1
        # Exact optimizers select their trees with rational comparisons.  The
        # floating test merely filters reports; exact equality can be checked
        # by replaying the saved cuts.
        if sub['D'] < pth['D'] - 1e-9:

            def replay(cuts, subset):
                def total(s):
                    return (
                        sum(x for i, x in enumerate(xs) if s >> i & 1)
                        if subset
                        else sum(xs[:s])
                    )

                rp, hp = F(1), 1
                for a, b in zip(cuts, cuts[1:]):
                    R, H, _ = norm([total(a), total(b) - total(a)])
                    rp *= R
                    hp *= H
                return rp, hp

            pr, ph = replay(pth['cuts'], False)
            sr, sh = replay(sub['cuts'], True)
            need(sr > pr, 'exact nonprefix advantage')
            found.append(
                dict(
                    seed=seed,
                    steps=18,
                    xs=[str(x) for x in xs],
                    interval=pth,
                    subsets=sub,
                    path_ratios=[str(pr), str(sr)],
                    path_height_products=[str(ph), str(sh)],
                    advantage=str(sr / pr),
                )
            )
    return dict(rows_checked=checked, strictly_improving=len(found), examples=found[:6])


def entropy_matching():
    """First test of the corrected entropy bound on arbitrary labeled trees."""
    rng = random.Random(3838527)
    checked = 0
    for n in range(2, 31):
        for _ in range(15):
            trees = list(range(n))
            nodes = []
            while len(trees) > 1:
                a = trees.pop(rng.randrange(len(trees)))
                b = trees.pop(rng.randrange(len(trees)))
                trees.append((a, b))

            def rec(t, dep):
                if isinstance(t, int):
                    return [t]
                sup = rec(t[0], dep + 1) + rec(t[1], dep + 1)
                nodes.append((min(sup), max(sup), dep + 1))
                return sup

            rec(trees[0], 0)
            free = set(range(1, n))
            assignment = []
            # Interval matching by earliest right endpoint.
            for lo, hi, d in sorted(nodes, key=lambda v: (v[1], v[0])):
                eligible = [k for k in free if lo < k <= hi]
                need(bool(eligible), 'Hall interval assignment')
                k = min(eligible)
                free.remove(k)
                assignment.append((k, d))
            need(not free, 'all boundaries assigned')
            e = [0] + [rng.randint(1, 40) for _ in range(n - 1)]
            nk = [sum(lo < k <= hi for lo, hi, _ in nodes) for k in range(n)]
            need(
                all(d <= nk[k] for k, d in assignment),
                'assigned depth bounded by span count',
            )
            E = sum(e)
            cost = sum(e[k] * nk[k] for k in range(1, n))
            # H <= log2(3) * mean internal depth, no floating decisions.
            prod = 1
            for w in e[1:]:
                prod *= w**w
            need(3**cost * prod >= E**E, 'corrected ternary entropy floor')
            checked += 1
    return dict(arbitrary_labeled_trees_checked=checked)


def nonprefix_fixtures():
    """Two-comparison source paths through up to two intervals, or complements.

    A finite restricted search, not an optimum over all labeled trees.
    """
    result = []
    for name in ('deep', 'crt'):
        xs = A.normalize(A.fixture(name, True)[0])
        n = len(xs)
        full = (1 << n) - 1
        ints = [
            sum(1 << k for k in range(i, j))
            for i in range(1, n)
            for j in range(i + 1, n + 1)
        ]
        masks = {1}
        for a in ints:
            masks.add(1 | a)
            masks.add(full ^ a)
            for b in ints:
                masks.add(1 | a | b)
                masks.add(full ^ (a | b))
        masks.discard(full)
        z = sum(xs)
        R0, H0, _ = norm(xs)
        rb, hb, _ = norm([xs[0], z - xs[0]])
        best = (rb, hb, 1)
        for mask in sorted(masks):
            if mask == 1:
                continue
            P = sum(xs[i] for i in range(n) if mask >> i & 1)
            ra, ha, _ = norm([xs[0], P - xs[0]])
            rc, hc, _ = norm([P, z - P])
            cand = (ra * rc, ha * hc, mask)
            if cand[0] > best[0] or (cand[0] == best[0] and cand[1] < best[1]):
                best = cand
        result.append(
            dict(
                name=name,
                candidates=len(masks),
                Phi=lg(R0),
                best_D=lg(R0 / best[0]),
                best_S=lg(best[1]),
                best_intermediate_mask=best[2],
                direct_D=lg(R0 / rb),
                exact_restricted_comparisons=True,
            )
        )
        print(name, result[-1], flush=True)
    return result


def positive_fold():
    xs = [27, 33, 4]
    old = norm(xs)[0]
    # Original toll column 4 -> (5*4)+(-4*4); absorb its negative piece
    # into either other positive coordinate. The source column itself is
    # still assigned once even when its output also contains a toll correction.
    a = [27, 33 - 16, 20]
    b = [27 - 16, 33, 20]
    need(sum(a) == sum(b) == sum(xs) == 64, 'fold endpoint')
    need(norm(a)[0] == F(64, 85) and norm(b)[0] == F(64, 605), 'paid positive folds')
    na = A.normalize(a)
    need(na == [27, 37] and norm(na)[0] == F(64, 37), 'normalized toll-side fold')
    # Source-side phase normalization absorbs the entire row: no remaining
    # multi-coordinate strict relation exists after this particular fold.
    nb = A.normalize(b)
    need(nb == [1], 'source-side fold becomes trivial after normalization')
    geo = []
    for aa, bb, n in ((2, 1, 12), (8, 5, 8), (27, 17, 6)):
        C = 2**aa - 3**bb
        ts = [3 ** (bb * n)] + [
            C * 2 ** (aa * k) * 3 ** (bb * (n - 1 - k)) for k in range(n)
        ]
        r = path_opt(ts)
        need(
            abs(r['D']) < 1e-9 and abs(r['S'] - aa * n) < 1e-9,
            'geometric path calibration',
        )
        # Exact version of the same certificate.
        rp = F(1)
        hp = 1
        P = ts[0]
        for t in ts[1:]:
            rr, hh, _ = norm([P, t])
            rp *= rr
            hp *= hh
            P += t
        need(rp == norm(ts)[0] and hp == 2 ** (aa * n), 'exact geometric calibration')
        geo.append(dict(a=aa, b=bb, n=n, sharp=r))
    return dict(
        original_ratio=str(old),
        toll_side_ratio=str(norm(a)[0]),
        source_side_ratio=str(norm(b)[0]),
        normalized_toll_ratio=str(norm(na)[0]),
        normalized_source_row=nb,
        geometric=geo,
    )
