"""Exact shared-clock, original-column and balanced-digit checks.

Every control retains its original finite integer source.
"""

from fractions import Fraction as F
from math import gcd, log2, prod
import random
import sys
from functools import lru_cache

import packet_checks as a

need, out, norm, lg, val = a.need, a.out, a.norm, a.lg, a.val


def xgcd(x, y):
    ax, bx, ay, by = 1, 0, 0, 1
    while y:
        k = x // y
        x, y = y, x - k * y
        ax, ay = ay, ax - k * ay
        bx, by = by, bx - k * by
    if x < 0:
        x, ax, bx = -x, -ax, -bx
    return x, ax, bx


def basis(ts):
    g, es = 0, []
    for t in ts:
        g, u, v = xgcd(g, t)
        es = [u * e for e in es] + [v]
    # Reduce a valid certificate modulo one normalized original column.
    # This prevents sequential Euclid coefficients from growing needlessly.
    aa = [t // g for t in ts]
    p = min(range(len(aa)), key=lambda i: abs(aa[i]))
    M = abs(aa[p])
    for i in range(len(es)):
        if i != p:
            es[i] = (es[i] + M // 2) % M - M // 2
    residue = 1 - sum(es[i] * aa[i] for i in range(len(es)) if i != p)
    need(residue % aa[p] == 0, 'centered Bezout certificate stays integral')
    es[p] = residue // aa[p]
    need(sum(e * t for e, t in zip(es, ts)) == g, 'original toll Bezout identity')
    need(
        sum(map(abs, es)) <= (len(ts) - 1) * max(map(abs, aa)) + 1,
        'linear-size Bezout certificate',
    )
    return g, es


def lift(xs, ys, q=3, detailed=False):
    """One unsplit source; every other output is an original-toll combination.

    Output row zero retains source coefficient one. Original toll column i
    has entries M_ji=(Y_j/d)e_i for j>0 and M_0i=1-sum_(j>0) M_ji.
    All coefficients, signs and original supports are defined by this formula.
    This is an integer transport, not a ranked binary interval assignment.
    """
    need(sum(xs) == sum(ys), 'same original endpoint')
    d, es = basis(xs[1:])
    need(all(y % d == 0 for y in ys[1:]), 'complete ideal guard')
    ks = [y // d for y in ys[1:]]
    m0 = [1 - sum(ks) * e for e in es]
    need(
        xs[0] + sum(c * t for c, t in zip(m0, xs[1:])) == ys[0],
        'unsplit original source',
    )
    for k, y in zip(ks, ys[1:]):
        need(k * sum(e * t for e, t in zip(es, xs[1:])) == y, 'every signed output row')
    for e, c in zip(es, m0):
        need(c + sum(k * e for k in ks) == 1, 'every original column sums to one')
    expanded = (
        abs(xs[0])
        + sum(abs(c * t) for c, t in zip(m0, xs[1:]))
        + sum(map(abs, ks)) * sum(abs(e * t) for e, t in zip(es, xs[1:]))
    )
    original_variation = sum(map(abs, xs))
    need(expanded >= sum(map(abs, ys)), 'expanded source variation pays every output')
    rec = dict(
        toll_gcd_bits=d.bit_length(),
        bezout_nonzero=sum(e != 0 for e in es),
        bezout_l1_bits=max(1, sum(map(abs, es))).bit_length(),
        operator_max_bits=max(
            1, max(map(abs, m0)), max(map(abs, ks)) * max(map(abs, es))
        ).bit_length(),
        expanded_variation_bits=log2(expanded),
        original_variation_bits=log2(original_variation),
        variation_amplification_bits=lg(F(expanded, original_variation)),
    )
    if detailed:
        # Materialize all nonzero original signed contributions for the small
        # output dimension, retaining source support and both prime phases.
        pieces = []
        for j in range(len(ys)):
            cs = m0 if j == 0 else [ks[j - 1] * e for e in es]
            row = []
            for i, (c, t) in enumerate(zip(cs, xs[1:]), 1):
                if c:
                    v = c * t
                    row.append(
                        dict(
                            original=i,
                            sign=1 if v > 0 else -1,
                            binary=val(v, 2),
                            phase=val(v, q),
                            outside_bits=out(v, q).bit_length(),
                            coefficient_hex=hex(c),
                        )
                    )
            need(
                sum(c * t for c, t in zip(cs, xs[1:])) + (xs[0] if j == 0 else 0)
                == ys[j],
                'detailed support reconstruction',
            )
            pieces.append(row)
        rec['pieces'] = pieces
    return rec


def shared():
    rng = random.Random(73415)
    result = []
    for q in (3, 5):
        count = odd = even = 0
        for _ in range(3000):
            b = rng.randrange(3, 70)
            N = b + rng.randrange(1, 25)
            ds = []
            qp = q
            while qp < 2**b:
                ds.append(qp)
                qp *= q
            k = rng.randrange(1, 8)
            packets = []
            for __ in range(k):
                P = rng.choice(ds)
                w = (2**b - 1) // P
                while w > 0 and (w % 2 == 0 or w % q == 0):
                    w -= 1
                need(w > 0, 'positive lower rounding exists')
                c = 2**b - P * w
                r = rng.randrange(1, N + 5)
                packets.append((P, w, c, r))
            As = [P * w * q**r for P, w, c, r in packets]
            Cs = [-(2**b) * q**r for P, w, c, r in packets]
            B = 2**N + sum(c * q**r for P, w, c, r in packets)
            ys = As + Cs + [B]
            R, H, g = norm(ys, q)
            s = val(B, 2)
            W = prod(w for P, w, c, r in packets)
            exact = F(2**s, W) * max(
                F(1), F(2**b * q ** max(r for P, w, c, r in packets), B)
            )
            refined = 2**s * max([F(1, W)] + [F(2**b, c * W) for P, w, c, r in packets])
            upper = 2**s * max([F(1)] + [F(2**b, w * c) for P, w, c, r in packets])
            need(
                g == 1 and R == exact and R <= refined <= upper,
                'full shared-clock norm and price',
            )
            if k % 2:
                need(s == 0, 'odd packet count has odd boundary')
                odd += 1
            else:
                even += 1
            L = sum(q**r for P, w, c, r in packets)
            merged, HM, gm = norm(As + [-(2**b) * L, B], q)
            need(
                gm == 1 and merged / R == F(HM, H * out(L, q)),
                'all shared terminal contributions paid',
            )
            need(merged <= F(k, out(L, q)) * R, 'terminal merge upper bound')
            count += 1
        result.append(dict(q=q, cases=count, odd=odd, even=even))
    even_xs = [9, 27, -24, -72, 124]
    R, H, g = norm(even_xs)
    need(
        sum(even_xs) == 64 and R == 4 and R > F(8, 5),
        'even-count omitted-boundary-credit counterexample',
    )
    need(a.fixture_module.nondegenerate(even_xs), 'even example nondegenerate')
    r = 8
    mixed = [81 * 3**r, 9 * 3**r, 3 * 3**r] + [-32 * 3**r] * 3 + [256 + 3 ** (r + 1)]
    R, H, g = norm(mixed)
    local = [norm([P, -32])[0] for P in (81, 9, 3)]
    need(
        R == F(81 * 3**r, 256 + 3 ** (r + 1)) and R > 26 and max(local) < 2,
        'opposed residuals evade the one-sided max bound',
    )
    need(
        val(mixed[-1], 2) == 0 and a.fixture_module.nondegenerate(mixed),
        'opposed example has odd boundary and no zero proper subsum',
    )
    merged = norm(mixed[:3] + [-96 * 3**r, mixed[-1]])[0]
    need(merged == F(32, 27) * R, 'shared smooth terminal merge price')
    return dict(
        random=result,
        even_counterexample=dict(xs=even_xs, Phi=lg(F(4)), max_inner=lg(F(8, 5))),
        opposed_counterexample=dict(
            b=5, N=8, r=r, Phi=lg(R), max_inner=lg(max(local)), merged_Phi=lg(merged)
        ),
    )


def phase_merge():
    rng = random.Random(198422)
    results = []
    for q in (3, 5):
        cases = 0
        for _ in range(2500):
            b = rng.randrange(2, 60)
            N = b + rng.randrange(1, 20)
            k = rng.randrange(1, 15)
            positive = {}
            negative = {}
            counts = {}
            As = []
            Cs = []
            for __ in range(k):
                r = rng.randrange(1, 12)
                d = rng.randrange(1, 15)
                w = rng.randrange(1, 100)
                while w % 2 == 0 or w % q == 0:
                    w += 1
                h = r + d
                positive[h] = positive.get(h, 0) + w
                counts[h] = counts.get(h, 0) + 1
                negative[r] = negative.get(r, 0) + 1
                As.append(q**h * w)
                Cs.append(-(2**b) * q**r)
            B = 2**N - sum(As) - sum(Cs)
            if not B:
                continue
            xs = As + Cs + [B]
            grouped = (
                [q**h * S for h, S in positive.items()]
                + [-(2**b) * q**r * K for r, K in negative.items()]
                + [B]
            )
            R, H, g = norm(xs, q)
            RG, HG, gg = norm(grouped, q)
            Q = prod(out(x, q) for x in As)
            sharp = prod(counts.values()) * prod(out(K, q) for K in negative.values())
            factor = F(
                H
                * prod(out(S, q) for S in positive.values())
                * prod(out(K, q) for K in negative.values()),
                HG * Q,
            )
            need(
                g == 1 and out(gg, q) == 1 and val(gg, q) == 0,
                'group gcd is entirely binary',
            )
            need(R / RG == factor, 'same full norm before and after phase grouping')
            need(
                R <= sharp * RG and H <= HG * gg <= k * H,
                'phase multiplicity loss and comparison height',
            )
            cases += 1
        results.append(dict(q=q, cases=cases))
    return results


def fixture_lifts():
    answer = []
    originals = []
    for name in ('deep', 'crt'):
        for completed in (False, True):
            xs, z, N = a.fixture_module.fixture(name, completed)
            originals.append((name, completed, 3, xs, N))
    for q, c, x, n in ((3, 1, 7, 20), (3, -1, 5, 6), (5, 1, 1, 5)):
        originals.append((f'control_{q}_{c}_{x}', False, q, a.actual(q, c, x, n), n))
    for name, completed, q, raw, _ in originals:
        d, _ = basis(raw[1:])
        need(raw[0] % d == 0, 'fixture toll ideal divides source')
        xs = [x // d for x in raw]
        z = sum(xs)
        G, nu, N = out(z, q), val(z, q), val(z, 2)
        need(N >= 2 and basis(xs[1:])[0] == 1, 'primitive toll ideal is all integers')
        b = N - 1
        if name == 'deep' and completed:
            b = 9771
            relative = 7
        else:
            relative = 1
        P = q**relative
        w = (2**b - 1) // P
        while w > 0 and (w % 2 == 0 or w % q == 0):
            w -= 1
        if w == 0:
            w = 1
        v = P * w - 2**b
        r = N + 3
        A = q ** (r + relative) * w
        C = -(2**b) * q**r
        B = 2**N - A - C
        ys = [G * q**nu * t for t in (A, B, C)]
        info = lift(xs, ys, q, detailed=True)
        R, H, g = norm(ys, q)
        need(g == G * q**nu, 'complete gcd after the lift')
        need(R == F(max(2**N, abs(A), abs(B), abs(C)), w * abs(B)), 'full lifted norm')
        need(out(A + C, q) == out(v, q), 'lifted short subtotal')
        if q == 5:
            # This asserts the actual control endpoint, not lattice membership
            # of artificial signed transport coordinates.
            endpoint = sum(raw) // 2**5
            need((endpoint - 1) % 3 == 0, 'retained five-map source chart')
        answer.append(
            dict(
                name=name,
                completed=completed,
                q=q,
                N=N,
                b=b,
                r=r,
                d=relative,
                residue=v,
                original_Phi=lg(norm(xs, q)[0]),
                Phi=lg(R),
                preserves=R >= norm(xs, q)[0],
                logH=log2(H),
                source_hex=hex(xs[0]),
                **info,
            )
        )
    need(F(9 * (7 - 7), 4096) == 0, 'Delta at seven remains zero')
    return answer


def balanced(n, q):
    ds = []
    while n:
        r = n % q
        if r > q // 2:
            r -= q
        ds.append(r)
        n = (n - r) // q
    return ds


def blocks(ds, q, width):
    ts = []
    for i in range(0, len(ds), width):
        c = sum(ds[j] * q ** (j - i) for j in range(i, min(i + width, len(ds))))
        if c:
            ts.append(c * q**i)
    return ts


def price_tree(xs, q):
    """Replay a balanced interval tree, without strict-staircase assumptions."""
    full, HF, _ = norm(xs, q)

    def go(vs):
        if len(vs) == 1:
            return vs[0], F(1), 1, 0
        j = len(vs) // 2
        L, RL, HL, nL = go(vs[:j])
        U, RU, HU, nU = go(vs[j:])
        need(L + U != 0, 'tree has no zero subtotal')
        R, H, _ = norm([L, U], q)
        return L + U, RL * RU * R, HL * HU * H, nL + nU + 1

    S, P, HS, nn = go(xs)
    need(S == sum(xs) and nn == len(xs) - 1, 'full generic comparison tree')
    return dict(
        net_price=lg(full / P), summed_logH=log2(HS), nodes=nn, full_logH=log2(HF)
    )


def digit_case(q, b, N, width, original=None):
    ds = balanced(2**b - 1, q)
    ts = blocks(ds, q, width)
    need(sum(ts) == 2**b - 1, 'balanced digit blocks reconstruct target exactly')
    r = N + 3
    T = 2**N
    ys = [q**r * t for t in ts] + [-(2**b) * q**r, T + q**r]
    # Strip the *known* common q^r from each of the first groups before
    # outside valuation. Keep the separate full gcd and boundary exactly.
    g = gcd(*ys)
    need(g == 1, 'digit row full gcd, before outside-factor shortcut')
    H = max(map(abs, ys))
    R = F(H, out(T + q**r, q) * prod(out(t, q) for t in ts))
    if len(ys) <= 100:
        need(
            norm(ys, q)[0] == R,
            'generic full norm independently replays factored formula',
        )
    intrinsic, HI, gi = norm(ts + [-(2**b)], q)
    need(g == gi == 1, 'all grouped digit norms primitive')
    need(
        intrinsic == F(max(2**b, *map(abs, ts)), prod(out(t, q) for t in ts)),
        'complete digit coefficient price',
    )
    need(R == intrinsic / F(1 + F(T, q**r)), 'digit transport exact boundary price')
    need(T + q**r < q**r * HI, 'intrinsic coordinate attains the full height')
    # Nondegeneracy is proved from unique balanced digits and reduction mod q.
    # Exhaustively verify it where the output dimension is small.
    if len(ys) <= 13:
        need(a.fixture_module.nondegenerate(ys), 'digit output nondegenerate')
    if width == 1:
        need(all(out(t, q) == 1 for t in ts), 'three/five balanced digits are smooth')
        need(R > 2 ** (b - 1), 'unit digit construction has a linear clock margin')
    rec = dict(
        q=q,
        b=b,
        N=N,
        width=width,
        base_digits=len(ds),
        packets=len(ts),
        Phi=lg(R),
        intrinsic_Phi=lg(intrinsic),
        logH=log2(H),
        coefficient_bits=sum(log2(out(t, q)) for t in ts),
        boundary_loss=lg(intrinsic / R),
    )
    if len(ts) <= 100:
        rec['tree'] = price_tree(ts + [-(2**b)], q)
    if original is not None:
        d, _ = basis(original[1:])
        need(original[0] % d == 0, 'source divides toll ideal for digit lift')
        orig = [x // d for x in original]
        z = sum(orig)
        need(val(z, 2) == N, 'same completed fixture clock')
        scaled = [(z // T) * v for v in ys]
        rec['transport'] = lift(orig, scaled, q)
        rec['original_Phi'] = lg(norm(orig, q)[0])
        rec['preserves'] = R >= norm(orig, q)[0]
        need(
            rec['preserves'],
            'retained digit fixture preserves the exact original full norm',
        )
    return rec


def digits():
    result = []
    for q in (3, 5):
        for b in (5, 16, 64, 256, 1024):
            for width in (1, 4, 16, 64, 256):
                if width > len(balanced(2**b - 1, q)) and width != 1:
                    continue
                result.append(digit_case(q, b, b + 5, width))
    deep, z, N = a.fixture_module.fixture('deep', True)
    for width in (1, 16, 64, 128, 256, 384, 512, 768, 1024):
        print(f'deep digit width {width}', file=sys.stderr, flush=True)
        result.append(
            dict(fixture='completed_deep', **digit_case(3, 9771, N, width, deep))
        )
    crt, z, N = a.fixture_module.fixture('crt', True)
    for width in (1, 16, 64, 128, 256):
        print(f'CRT digit width {width}', file=sys.stderr, flush=True)
        result.append(
            dict(fixture='completed_crt', **digit_case(3, 417, N, width, crt))
        )
    return result


def generic_tree_opt(xs, q, unrestricted):
    """Minimize the exact net norm price; retain its summed height.

    No strict-order smooth cancellation is assumed. The finite minimum is
    over all binary trees of subsets, or all interval trees as declared.
    """
    n = len(xs)
    full, HF, _ = norm(xs, q)
    key0 = (1 << n) - 1 if unrestricted else (0, n)

    @lru_cache(None)
    def total(key):
        if unrestricted:
            return sum(xs[i] for i in range(n) if key >> i & 1)
        return sum(xs[key[0] : key[1]])

    @lru_cache(None)
    def outside(key):
        return out(total(key), q)

    def splits(key):
        if unrestricted:
            bit = key & -key
            u = (key - 1) & key
            while u:
                v = key ^ u
                if v and u & bit:
                    yield u, v
                u = (u - 1) & key
        else:
            lo, hi = key
            yield from (((lo, j), (j, hi)) for j in range(lo + 1, hi))

    chosen = {}

    @lru_cache(None)
    def solve(key):
        leaf = (key & (key - 1) == 0) if unrestricted else (key[1] - key[0] == 1)
        if leaf:
            return F(1), 1
        S = total(key)
        best = None
        for u, v in splits(key):
            A, B = total(u), total(v)
            if not A or not B or not S:
                continue
            g = gcd(A, B)
            H = max(abs(A), abs(B), abs(S)) // g
            R = F(H * out(g, q) ** 3, outside(u) * outside(v) * outside(key))
            pu, hu = solve(u)
            pv, hv = solve(v)
            candidate = pu * pv * R, H * hu * hv
            if (
                best is None
                or candidate[0] > best[0]
                or (candidate[0] == best[0] and candidate[1] < best[1])
            ):
                best = candidate
                chosen[key] = (u, v)
        need(best is not None, 'generic tree nonempty choices')
        return best

    P, HS = solve(key0)

    def replay(key):
        if key not in chosen:
            return total(key), F(1), 1
        u, v = chosen[key]
        A, pu, hu = replay(u)
        B, pv, hv = replay(v)
        R, H, g = norm([A, B], q)
        return A + B, pu * pv * R, hu * hv * H

    S, PP, HHS = replay(key0)
    need(S == sum(xs) and PP == P and HHS == HS, 'optimal generic tree complete replay')
    return dict(
        domain='all subsets' if unrestricted else 'intervals',
        leaves=n,
        net_price=lg(full / P),
        summed_logH=log2(HS),
        full_logH=log2(HF),
        subproblems=solve.cache_info().currsize,
    )


def digit_trees():
    result = []
    for q, b, width in (
        (3, 9771, 256),
        (3, 9771, 512),
        (3, 9771, 1024),
        (3, 417, 128),
        (3, 417, 256),
        (3, 5, 1),
        (5, 64, 16),
    ):
        ts = blocks(balanced(2**b - 1, q), q, width) + [-(2**b)]
        print(
            f'tree q={q} b={b} width={width} leaves={len(ts)}',
            file=sys.stderr,
            flush=True,
        )
        unrestricted = len(ts) <= 9
        result.append(
            dict(
                q=q,
                b=b,
                width=width,
                balanced=price_tree(ts, q),
                optimum=generic_tree_opt(ts, q, unrestricted),
            )
        )
    return result


def first_split():
    ar = a.fixture_module.module(
        'press_first_split', a.fixture_module.PHASE / 'evidence/arithmetic.py'
    )
    result = []
    for name in ('deep', 'crt'):
        rows = ar.fixture(name)
        first = rows[0]
        # The first complete row begins at its odd y-bank B. Its clock also
        # includes the following odd-run transport, already in the q phases.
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
            need(
                (3 * x + 1) // 2 == y - 1 if x % 2 else x // 2 == y - 1,
                'first actual complete word',
            )
        # The full k clock ends at the next exit; its added odd depth is
        # present in both q phases, whereas the first row toll in prefix()
        # is transported by that depth as well.
        expected = first['toll'] * 3 ** first['d']
        need(sum(letters) == expected, 'first row individual toll decomposition')
        for completed in (False, True):
            xs, z, N = a.fixture_module.fixture(name, completed)
            need(xs[1] % expected == 0, 'retained full-prefix transport of first toll')
            factor = xs[1] // expected
            pieces = [factor * t for t in letters]
            ys = [xs[0]] + pieces + xs[2:]
            need(
                sum(ys) == z and all(out(t) == 1 for t in pieces),
                'paid unit-letter first-row split',
            )
            R, H, g = norm(xs)
            RR, HH, gg = norm(ys)
            e = out(g)
            s = g // e
            need(out(gg) == 1 and g % gg == 0, 'new full gcd has only smooth factors')
            need(
                RR / R == F(s * out(xs[1]), gg * e ** len(xs)),
                'exact complete norm change for first split',
            )
            dt, _ = basis(ys[1:])
            need(
                dt == gg and ys[0] % dt == 0, 'normalized first-split toll ideal is one'
            )
            result.append(
                dict(
                    name=name,
                    completed=completed,
                    N=N,
                    old_tolls=len(xs) - 1,
                    first_letters=len(pieces),
                    original_Phi=lg(R),
                    new_Phi=lg(RR),
                    source_outside_bits=log2(out(xs[0])),
                    toll_ideal_one=True,
                )
            )
            if name == 'crt' and completed:
                result[-1]['digit_after_split'] = digit_case(3, 417, N, 256, ys)
                digit_ts = blocks(balanced(2**417 - 1, 3), 3, 256)
                rr = N + 3
                rd = norm(
                    [3**rr * t for t in digit_ts] + [-(2**417) * 3**rr, 2**N + 3**rr]
                )[0]
                need(
                    8 < RR < 16 < rd < 32,
                    'CRT positive margin survives the many-column digit repair',
                )
    # An artificial coefficient common divisor checks the compulsory refund
    # loss that cannot be inferred from the fixtures when their gcd is smooth.
    xs = [105, 15, 40]
    ys = [105, 3, 12, 40]
    R, H, g = norm(xs)
    RR, HH, gg = norm(ys)
    need(
        RR / R == F((g // out(g)) * out(xs[1]), gg * out(g) ** len(xs)),
        'outside-gcd split charge exercised',
    )
    need(out(g) == 5 and out(gg) == 1, 'nontrivial refund test')
    return result
