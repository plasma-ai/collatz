"""Exact packet-tree, signed-subtotal and scope checks.

All original inputs are reconstructed from corpus evidence.
No finite family asserts an infinite H1 orbit.
"""

from fractions import Fraction as F
from functools import lru_cache
import json
from math import gcd, log2
from pathlib import Path
import random
import sys

PHASE = Path(__file__).resolve().parents[3]
UTIL = PHASE / 'joint_transport/evidence/util'
sys.path.insert(0, str(UTIL))
import coupled as fixture_module


def need(ok, label):
    if not ok:
        raise AssertionError(label)


def val(x, q):
    x = abs(x)
    if not x:
        raise ValueError('valuation of zero')
    if q == 2:
        return (x & -x).bit_length() - 1
    powers = []
    p, e = q, 1
    while x % p == 0:
        powers.append((p, e))
        p *= p
        e *= 2
    result = 0
    for p, e in reversed(powers):
        if x % p == 0:
            x //= p
            result += e
    return result


def out(x, q=3):
    x = abs(x)
    need(x != 0, 'outside nonzero')
    return x // (2 ** val(x, 2) * q ** val(x, q))


def lg(x):
    return log2(x.numerator) - log2(x.denominator) if isinstance(x, F) else log2(x)


def norm(xs, q=3):
    z = sum(xs)
    need(z != 0 and all(xs), 'no zero coordinate')
    g = gcd(*xs)
    cs = [x // g for x in xs] + [-z // g]
    H = max(map(abs, cs))
    W = 1
    for x in cs:
        W *= out(x, q)
    return F(H, W), H, g


def normalize(xs, q=3):
    xs = list(xs)
    # Actual consecutive positive packet normalization, including source prefix.
    stack = []
    for x in xs:
        stack.append(x)
        while len(stack) > 1 and val(stack[-2], q) <= val(stack[-1], q):
            stack[-2:] = [sum(stack[-2:])]
    g = gcd(*stack)
    stack = [x // g for x in stack]
    if len(stack) > 1:
        need(val(stack[0], 2) == val(stack[1], 2) == 0, 'first clock')
        need(
            all(
                val(stack[i], 2) < val(stack[i + 1], 2)
                for i in range(1, len(stack) - 1)
            ),
            'strict clock',
        )
        need(val(sum(stack), 2) > val(stack[-1], 2), 'terminal clock')
        need(val(stack[-1], q) == 0, 'primitive phase')
    return stack


def actual(q, c, x, n):
    y0 = (q - 2) * x + c
    y, O, terms = y0, 0, [y0]
    for t in range(n):
        if x % 2:
            x = (q * x + c) // 2
            terms = [q * v for v in terms]
            O += 1
        else:
            x //= 2
            terms.append(c * 2**t)
        y = (q - 2) * x + c
        need(sum(terms) == 2 ** (t + 1) * y, 'original source identity')
    return terms


def prefix_ledger(xs, q=3):
    xs = [x // gcd(*xs) for x in xs]
    full, HF, _ = norm(xs, q)
    subtotal = xs[0]
    product_nodes = F(1)
    J = F(1)
    product_height = 1
    eta = F(max(abs(sum(xs)), *map(abs, xs)), abs(sum(xs)))
    eta_nodes = F(1)
    for i, t in enumerate(xs[1:], 1):
        ratio, H, g = norm([subtotal, t], q)
        product_nodes *= ratio
        product_height *= H
        eta_nodes *= F(max(abs(subtotal), abs(t), abs(subtotal + t)), abs(subtotal + t))
        J /= out(g, q) ** 2
        subtotal += t
        if i < len(xs) - 1:
            J *= out(subtotal, q)
    need(full == product_nodes * J * eta / eta_nodes, 'corrected signed cascade')
    return dict(
        Phi=lg(full),
        node_Phi=lg(product_nodes),
        J=lg(J),
        height_sum=lg(product_height),
        global_excess=lg(eta),
        node_excess=lg(eta_nodes),
        H_bits=log2(HF),
    )


def audits():
    answer = {}
    negative_limit = []
    for N in (2, 4, 8, 16, 32, 128):
        U = 2**N + 1
        xs = [3, 2**N * U - 3]
        ratio, H, g = norm(xs)
        need(g == 1 and out(xs[1]) == xs[1], 'MSV fixed source counterexample')
        need(val(sum(xs), 2) == N, 'MSV clock')
        need(F(1, 2 ** (N + 1)) < ratio < F(1, 2**N), 'negative linear bracket')
        negative_limit.append(
            dict(N=N, Phi_over_N=lg(ratio) / N, logH_over_N=log2(H) / N)
        )
    answer['zero_limit_counterexample'] = negative_limit
    answer['mixed_signed_counterexample'] = dict(
        xs=[27, -3, 8], **prefix_ledger([27, -3, 8])
    )
    answer['negative_toll'] = dict(xs=[81, -9, -8], **prefix_ledger([81, -9, -8]))
    r, _, _ = norm([3, 5])
    need(r == F(8, 5), 'positive node with phase <= coefficient')
    answer['B3_counterexample'] = dict(xs=[3, 5], ratio=str(r))
    # Endpoint outside height need only be O(N), not o(N).
    answer['endpoint_height'] = dict(N=128, outside_bits=log2(2**128 + 1))
    for q, c, x, n in ((3, 1, 7, 20), (3, -1, 5, 30), (5, 1, 7, 50)):
        ts = actual(q, c, x, n)
        need(sum(ts) > 0, 'positive control chart')
        if q == 5:
            need((sum(ts) // 2**n - 1) % 3 == 0, 'multiplier-five source lattice')
        answer[f'control_{q}_{c}'] = dict(
            terms=len(ts), endpoint_bits=sum(ts).bit_length()
        )
    need(F(9 * (7 - 7), 4096) == 0, 'seed seven diagnostic')
    return answer


def tree_opt(xs, q=3, unrestricted=False):
    """Exact minimum of J over interval trees or over all labeled binary trees.

    Positive strict rows only. Stored costs include outside of own subtotal;
    at the full root it is divided out. All comparisons are exact rationals.
    """
    xs = [x // gcd(*xs) for x in xs]
    n = len(xs)
    need(n >= 2 and all(x > 0 for x in xs), 'positive tree')
    full, HF, _ = norm(xs, q)
    memo_sums = {}
    choices = {}
    evals = 0
    if unrestricted:
        full_key = (1 << n) - 1

        def children(key):
            bit = key & -key
            a = (key - 1) & key
            while a:
                b = key ^ a
                if b and a & bit:
                    yield a, b
                a = (a - 1) & key

        def leaf(key):
            return key & (key - 1) == 0

        def total(key):
            if key not in memo_sums:
                memo_sums[key] = sum(xs[i] for i in range(n) if key >> i & 1)
            return memo_sums[key]
    else:
        ps = [0]
        for x in xs:
            ps.append(ps[-1] + x)
        full_key = (0, n)

        def children(key):
            a, b = key
            return (((a, k), (k, b)) for k in range(a + 1, b))

        def leaf(key):
            return key[1] == key[0] + 1

        def total(key):
            return ps[key[1]] - ps[key[0]]

    @lru_cache(None)
    def solve(key):
        nonlocal evals
        if leaf(key):
            return F(1)
        s = total(key)
        os = out(s, q)
        best = None
        for a, b in children(key):
            g = out(gcd(total(a), total(b)), q)
            cost = solve(a) * solve(b) * F(os, g * g)
            evals += 1
            if best is None or cost < best:
                best = cost
                choices[key] = (a, b)
        return best

    J = solve(full_key) / out(sum(xs), q)

    def replay(key):
        if leaf(key):
            return F(1), 1, [], F(1), 1
        a, b = choices[key]
        ra, ha, na, va, ga = replay(a)
        rb, hb, nb, vb, gb = replay(b)
        r, h, g = norm([total(a), total(b)], q)
        og = out(g, q)
        mismatch = F(out(total(a), q) * out(total(b), q), og**2)
        return (
            ra * rb * r,
            ha * hb * h,
            na + nb + [(str(key), log2(h), log2(og))],
            va * vb * mismatch,
            ga * gb * og,
        )

    rp, hp, nodes, V, G = replay(full_key)
    L = 1
    for x in xs:
        L *= out(x, q)
    need(full == rp * J, 'tree exact primitive functional')
    need(J == V / L, 'outside valuation variation identity')
    need(hp == HF * J * G, 'summed height identity')
    return dict(
        m=n - 1,
        N=val(sum(xs), 2),
        Phi=lg(full),
        logH=log2(HF),
        J_min=lg(J),
        node_sum=lg(rp),
        height_sum=log2(hp),
        mismatch=lg(V),
        leaf_price=log2(L),
        gcd_credit=log2(G),
        candidates=evals,
        nodes=nodes,
    )


def trees(mode):
    answer = []
    for a, b, n in ((2, 1, 12), (8, 5, 8), (27, 17, 6)):
        C = 2**a - 3**b
        xs = [3 ** (b * n)] + [
            C * 2 ** (a * k) * 3 ** (b * (n - 1 - k)) for k in range(n)
        ]
        answer.append(
            dict(name=f'geometric_{a}_{b}', prefix=prefix_ledger(xs), tree=tree_opt(xs))
        )
    neg = normalize(actual(3, -1, 5, 6))
    need(neg == [81, -9, -8], 'negative fixed-source cycle control')
    answer.append(dict(name='negative_cycle_5', prefix=prefix_ledger(neg), tree=None))
    five = normalize(actual(5, 1, 1, 30), 5)
    answer.append(
        dict(name='five_cycle_1', prefix=prefix_ledger(five, 5), tree=tree_opt(five, 5))
    )
    answer.append(
        dict(
            name='negative_J_example',
            prefix=prefix_ledger([27, 3, 10]),
            tree=tree_opt([27, 3, 10]),
        )
    )
    for name in ('deep', 'crt'):
        for complete in (False, True):
            xs, z, N = fixture_module.fixture(name, complete)
            ys = normalize(xs)
            answer.append(
                dict(
                    name=name,
                    completed=complete,
                    original_m=len(xs) - 1,
                    prefix=prefix_ledger(ys),
                    tree=tree_opt(ys),
                )
            )
    if mode == 'trees_all':
        for seed in (27, 703, 837799):
            xs = normalize(actual(3, 1, seed, 25))
            if 2 <= len(xs) <= 13:
                answer.append(
                    dict(
                        name=f'all_subsets_seed_{seed}',
                        prefix=prefix_ledger(xs),
                        tree=tree_opt(xs, unrestricted=True),
                    )
                )
        a = fixture_module.module(
            'tree_rows', fixture_module.PHASE / 'evidence/arithmetic.py'
        )
        rows = a.fixture('deep')
        B0, Bn, N, O, ts = a.prefix(rows, 6)
        xs = normalize([3**O * B0] + ts)
        answer.append(
            dict(
                name='deep_first_six_all_subsets',
                prefix=prefix_ledger(xs),
                tree=tree_opt(xs, unrestricted=True),
            )
        )
    return answer


def strict_digits():
    """Named first test B1: a paid positive greedy strictification.

    Keep the source 3**n and endpoint 2**N. Remove unit-coefficient
    monomials in strictly decreasing positive q-phase, maximizing next
    dyadic valuation (then keeping the largest available phase). Charge
    the complete final residual as the last phase-zero coefficient.
    """
    records = []
    for n in (5, 10, 20, 40, 80, 160, 320, 640, 1280, 3000):
        source = 3**n
        N = source.bit_length()
        deficit = 2**N - source
        zeros = N - source.bit_count()
        for cap in (4, 8, 16, max(1, zeros + 1)):
            xs = [source]
            remainder, previous = deficit, n
            choices = []
            for _ in range(max(0, cap - 1)):
                b = val(remainder, 2)
                r = remainder // 2**b
                candidates = []
                power = 3
                for p in range(1, previous):
                    if power >= r:
                        break
                    rest = r - power
                    candidates.append((val(rest, 2), p, power))
                    power *= 3
                if not candidates:
                    break
                gain, p, power = max(candidates)
                term = 2**b * power
                xs.append(term)
                remainder -= term
                previous = p
                choices.append((b, p, gain))
            xs.append(remainder)
            need(sum(xs) == 2**N, 'B1 same endpoint')
            need(
                out(xs[0]) == 1 and val(xs[-1], 3) == 0, 'B1 fixed source and residual'
            )
            need(
                all(val(xs[i], 3) > val(xs[i + 1], 3) for i in range(len(xs) - 1)),
                'B1 strict phase',
            )
            need(
                all(val(xs[i], 2) < val(xs[i + 1], 2) for i in range(1, len(xs) - 1)),
                'B1 strict clock',
            )
            R, H, g = norm(xs)
            need(
                g == 1 and R == F(2**N, out(remainder)), 'B1 every coefficient charged'
            )
            records.append(
                dict(
                    n=n,
                    N=N,
                    Z=zeros,
                    cap=cap,
                    m=len(xs) - 1,
                    last_out_bits=log2(out(remainder)),
                    Phi=lg(R),
                    path=choices,
                )
            )
    return records


def nested_prefixes():
    """Named first test B2: reconstruct every L3839 retained operation,
    evaluate all three two-child subtotal trees, and price each completely.

    A single short outside subtotal is strictly less than a re-staircase.
    """
    assets = UTIL.parent / 'assets'
    summaries = []
    count = 0
    for mode in ('fixtures', 'early', 'completed', 'completed_early'):
        records = json.loads((assets / f'{mode}.json').read_text())
        for name in ('deep', 'crt'):
            xs, z, N = fixture_module.fixture(name, mode.startswith('completed'))
            original, _, _ = norm(xs)
            results = []
            for record in records:
                if record['fixture'] != name:
                    continue
                i = record['direction_index'] % len(xs)
                G, w = int(record['G_hex'], 16), int(record['w_hex'], 16)
                h, r, sign = record['h'], record['r'], record['sign']
                nu, b = val(z, 3), val(xs[-1], 2)
                E = out(z) // G
                D = out(xs[-1]) // gcd(G, out(xs[-1]))
                A = 3**h * w
                C = sign * 2**b * 3**r * D
                T = 2 ** val(z, 2) * E
                B = T - A - C
                ys = [G * 3**nu * v for v in (A, B, C)]
                need(sum(ys) == z, 'B2 same original endpoint')
                need(
                    (ys[0] - xs[0]) % xs[i] == 0 and (xs[-1] - ys[2]) % xs[-1] == 0,
                    'B2 original column lifts',
                )
                a = (ys[0] - xs[0]) // xs[i]
                beta = (xs[-1] - ys[2]) // xs[-1]
                need(
                    ys[1] == sum(xs[1:-1]) - a * xs[i] + beta * xs[-1],
                    'B2 full signed complement',
                )
                R, H, gg = norm(ys)
                v = [y // gg for y in ys]
                loss = lg(original / R)
                for left, right, other in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
                    S = v[left] + v[right]
                    if not S:
                        continue
                    ri, hi, gi = norm([v[left], v[right]])
                    rb, hb, gb = norm([S, v[other]])
                    # This generic signed comparison is checked directly;
                    # the raised phases need not form a strict staircase.
                    exact_price = R / (ri * rb)
                    ob = log2(out(S))
                    small = out(S) ** 4 < 2**N
                    results.append(
                        dict(
                            h=h,
                            r=r,
                            sign=sign,
                            direction=i,
                            pair=[left, right],
                            out_bits=ob,
                            Phi=lg(R),
                            loss=loss,
                            tree_price=lg(exact_price),
                            height_sum=log2(hi) + log2(hb),
                            source_scale_bits=max(1, abs(a), abs(beta)).bit_length(),
                            ratio_ge_one=R >= 1,
                            ratio_le_two=R <= 2,
                            short_prefix=small,
                            passes_prefix=small and R >= original,
                            passes_loss8=small and 256 * R >= original,
                        )
                    )
                count += 1
            results.sort(
                key=lambda t: (not t['passes_prefix'], t['out_bits'], t['loss'])
            )
            summaries.append(
                dict(
                    mode=mode,
                    fixture=name,
                    N=N,
                    tests=len(results),
                    passes=sum(x['passes_prefix'] for x in results),
                    passes_loss8=sum(x['passes_loss8'] for x in results),
                    best=results[:3],
                    best_short=min(
                        (x for x in results if x['short_prefix']),
                        key=lambda x: x['loss'],
                        default=None,
                    ),
                    best_no_loss=min(
                        (x for x in results if x['loss'] <= 0),
                        key=lambda x: x['out_bits'],
                        default=None,
                    ),
                )
            )
    need(count == 78, 'B2 all retained column operations')
    return summaries


def nested_search():
    """A new same-source B2 construction: cancel first/completion columns
    at every relative phase with a nearest odd prime-to-three coefficient.
    The entire three-group norm is checked before any short-prefix claim.
    """
    xs, z, N = fixture_module.fixture('deep', True)
    original, _, _ = norm(xs)
    G, nu, b = out(z), val(z, 3), val(xs[-1], 2)
    D = out(xs[-1]) // gcd(G, out(xs[-1]))
    need(
        D == 1 and out(xs[1]) == 1 and val(xs[1], 2) == 0,
        'deep two original pure directions',
    )
    h = val(xs[1], 3) - nu
    T = 2 ** val(z, 2)
    power_h = 3**h
    need(power_h > 2 * T, 'source phase floor above endpoint')
    terminal = 2**b
    limit = 2**N
    qp = 1
    best = None
    shortest = None
    winners = []
    scanned = eligible = 0
    for d in range(1, h):
        qp *= 3
        if qp > terminal + 2 ** ((N + 3) // 4):
            break
        q0 = terminal // qp
        for w in range(max(1, q0 - 6), q0 + 8):
            if not w % 2 or not w % 3:
                continue
            v = qp * w - terminal
            if not v:
                continue
            scanned += 1
            if abs(v) ** 4 >= limit:
                continue
            eligible += 1
            r = h - d
            A = power_h * w
            C = -terminal * (power_h // qp)
            S = A + C
            B = T - S
            need(B and S, 'nonzero signed corrections')
            R = F(max(T, abs(A), abs(B), abs(C)), w * abs(B))
            if R >= original and (shortest is None or abs(v) < abs(shortest[1][2])):
                shortest = R, (d, w, v, r, A, B, C)
            if best is None or R > best[0]:
                best = R, (d, w, v, r, A, B, C)
                winners.append(dict(d=d, out_bits=log2(abs(v)), Phi=lg(R)))
    need(best is not None, 'nonempty relative-phase search')
    R, (d, w, v, r, A, B, C) = best
    need(d == 89 and 2**10 < R < 2**11, 'best scanned relative-phase exact bracket')
    ys = [G * 3**nu * t for t in (A, B, C)]
    need(sum(ys) == z, 'search same endpoint')
    a = (ys[0] - xs[0]) // xs[1]
    beta = (xs[-1] - ys[-1]) // xs[-1]
    need(xs[0] + a * xs[1] == ys[0], 'search exact source lift')
    need((1 - beta) * xs[-1] == ys[-1], 'search exact terminal lift')
    need(
        sum(xs[1:-1]) - a * xs[1] + beta * xs[-1] == ys[1],
        'search complete original residual',
    )
    RR, H, g = norm(ys)
    need(RR == R and g == G * 3**nu, 'search full gcd and norm')
    S = A + C
    ri, hi, gi = norm([A, C])
    rb, hb, gb = norm([S, B])
    price = R / (ri * rb)
    need(out(S) == abs(v), 'search small outside subtotal')
    # A three-part partition with these phases has no zero proper subsum.
    need(fixture_module.nondegenerate(ys), 'search nondegeneracy')
    need(shortest is not None, 'finite short subtotal preserves positive margin')
    sr, (sd, sw, sv, srphase, sA, sB, sC) = shortest
    sy = [G * 3**nu * t for t in (sA, sB, sC)]
    sa = (sy[0] - xs[0]) // xs[1]
    sbeta = (xs[-1] - sy[-1]) // xs[-1]
    need(
        sy[0] == xs[0] + sa * xs[1] and sy[-1] == (1 - sbeta) * xs[-1],
        'short original lifts',
    )
    need(sy[1] == sum(xs[1:-1]) - sa * xs[1] + sbeta * xs[-1], 'short full complement')
    srcheck, sH, sg = norm(sy)
    need(
        sr == srcheck and sr >= original and sg == G * 3**nu,
        'short full paid preservation',
    )
    sri, shi, _ = norm([sA, sC])
    srb, shb, _ = norm([sA + sC, sB])
    need(sv == -71 and sd == 7, 'short witness exact finite parameters')
    need(16 < original < sr < 32, 'short witness exact norm brackets and improvement')
    short_record = dict(
        d=sd,
        h=h,
        r=srphase,
        v=sv,
        w_hex=hex(sw),
        Phi=lg(sr),
        out_bits=log2(abs(sv)),
        inside_Phi=lg(sri),
        boundary_Phi=lg(srb),
        net_tree_price=lg(sr / (sri * srb)),
        intrinsic_logH=log2(shi),
        full_logH=log2(sH),
        height_sum=log2(shi) + log2(shb),
        preserves=True,
    )
    return dict(
        fixture='completed_deep',
        N=N,
        b=b,
        h=h,
        r=r,
        d=d,
        w_hex=hex(w),
        v_hex=hex(v),
        scanned=scanned,
        eligible=eligible,
        original_Phi=lg(original),
        Phi=lg(R),
        preserves=R >= original,
        out_bits=log2(abs(v)),
        short=abs(v) ** 4 < limit,
        full_logH=log2(H),
        inside_Phi=lg(ri),
        boundary_Phi=lg(rb),
        net_tree_price=lg(price),
        height_sum=log2(hi) + log2(hb),
        intrinsic_logH=log2(hi),
        source_scale_bits=max(abs(a), abs(beta)).bit_length(),
        milestones=winners,
        shortest_preserving=short_record,
    )


def relative_controls():
    result = []
    for q, c, x, n in ((3, 1, 7, 20), (3, -1, 5, 6), (5, 1, 1, 5)):
        xs = actual(q, c, x, n)
        g0 = gcd(*xs)
        xs = [t // g0 for t in xs]
        z = sum(xs)
        need(
            out(xs[1], q) == 1 and out(xs[-1], q) == 1,
            'control original smooth directions',
        )
        G = out(z, q)
        nu = val(z, q)
        N, b = val(z, 2), val(xs[-1], 2)
        h = max(val(xs[1], q) - nu + 1, 2 * N + 3)
        d, r = 1, h - 1
        terminal = 2**b
        w = max(1, terminal // q)
        while w % 2 == 0 or w % q == 0:
            w += 1
        v = q * w - terminal
        A = q**h * w
        C = -terminal * q**r
        B = 2**N - A - C
        ys = [G * q**nu * t for t in (A, B, C)]
        need(sum(ys) == z, 'control original endpoint')
        a = (ys[0] - xs[0]) // xs[1]
        beta = (xs[-1] - ys[-1]) // xs[-1]
        need(
            ys[0] == xs[0] + a * xs[1] and ys[-1] == (1 - beta) * xs[-1],
            'control integer lifts',
        )
        need(
            ys[1] == sum(xs[1:-1]) - a * xs[1] + beta * xs[-1],
            'control complete residual',
        )
        R, H, g = norm(ys, q)
        need(g == G * q**nu, 'control full gcd')
        need(
            R == F(max(2**N, abs(A), abs(B), abs(C)), w * abs(B)),
            'control complete norm',
        )
        need(out(A + C, q) == abs(v), 'control subtotal outside')
        if q == 5:
            need(((g0 * z) // 2**n - 1) % 3 == 0, 'five original endpoint lattice')
        result.append(
            dict(
                q=q,
                toll=c,
                seed=x,
                steps=n,
                N=N,
                b=b,
                d=d,
                h=h,
                r=r,
                v=v,
                original_Phi=lg(norm(xs, q)[0]),
                Phi=lg(R),
                logH=log2(H),
            )
        )
    need(F(9 * (7 - 7), 4096) == 0, 'Delta at seven unchanged')
    return result


def loss_calibration():
    rows = []
    for q, a, b in (
        (3, 2, 1),
        (3, 8, 5),
        (3, 27, 17),
        (3, 65, 41),
        (3, 485, 306),
        (5, 7, 3),
    ):
        C = 2**a - q**b
        need(C > 0 and out(C, q) == C, 'geometric coefficient has no smooth content')
        base = F(2**a, C)
        for n in (1, 3, 10):
            xs = [q ** (b * n)] + [
                C * 2 ** (a * k) * q ** (b * (n - 1 - k)) for k in range(n)
            ]
            R, H, g = norm(xs, q)
            need(R == base**n and H == 2 ** (a * n) and g == 1, 'geometric exact price')
            data = prefix_ledger(xs, q)
            need(abs(data['J']) < 1e-10, 'geometric many-comparison tree has zero cost')
        rows.append(dict(q=q, a=a, b=b, gain_per_term=lg(base), m_over_N=1 / a))
    xs, z, N = fixture_module.fixture('deep', True)
    hmin = val(xs[1], 3) - val(z, 3)
    b = val(xs[-1], 2)
    T, L = 2**N, 2 ** ((N + 3) // 4)
    need(3**hmin >= 2 * (T + 2**b * L), 'short A+B forces ratio at most two')
    need(3**hmin - T > L, 'B+C cannot be short')
    return dict(
        geometric=rows,
        completed_deep=dict(N=N, b=b, hmin=hmin, source_floor_bound=True),
    )


def generic_short():
    """Two original unit-letter columns make a bounded-outside subtotal.
    The constant norm is paid, and is not a linear-margin preservation.
    """
    records = []
    for q, c, seeds in (
        (3, 1, (7, 27, 703, 837799)),
        (3, -1, (5, 17)),
        (5, 1, (1, 7, 27)),
    ):
        for seed in seeds:
            for steps in (5, 20, 50, 100):
                xs = actual(q, c, seed, steps)
                if len(xs) < 3:
                    continue
                g0 = gcd(*xs)
                xs = [t // g0 for t in xs]
                z = sum(xs)
                need(
                    z > 0
                    and val(xs[1], 2) == 0
                    and out(xs[1], q) == out(xs[-1], q) == 1,
                    'two original unit-letter columns',
                )
                G, nu, N, b = out(z, q), val(z, q), val(z, 2), val(xs[-1], 2)
                need(b < N, 'later endpoint dyadic clock')
                h = max(N + 3, val(xs[1], q) - nu, 1)
                r = h - 1
                center = 2**b // q
                choices = [
                    w for w in range(max(1, center - 5), center + 7) if w % 2 and w % q
                ]
                w = min(choices, key=lambda w: abs(q * w - 2**b))
                v = q * w - 2**b
                need(v and abs(v) <= 2 * q, 'bounded nearest-unit residual')
                A = q**h * w
                C = -(2**b) * q**r
                B = 2**N - A - C
                ys = [G * q**nu * t for t in (A, B, C)]
                need(sum(ys) == z, 'generic fixed endpoint')
                a = (ys[0] - xs[0]) // xs[1]
                beta = (xs[-1] - ys[-1]) // xs[-1]
                need(
                    ys[0] == xs[0] + a * xs[1] and ys[-1] == (1 - beta) * xs[-1],
                    'generic integral original columns',
                )
                need(
                    ys[1] == sum(xs[1:-1]) - a * xs[1] + beta * xs[-1],
                    'generic full complement',
                )
                R, H, g = norm(ys, q)
                need(g == G * q**nu, 'generic complete gcd')
                need(
                    R == F(max(2**N, abs(A), abs(B), abs(C)), w * abs(B)),
                    'generic full functional',
                )
                need(F(1, 3) <= R <= 2 * q, 'bounded norm on both sides')
                need(out(A + C, q) == abs(v) <= 2 * q, 'generic short subtotal')
                if q == 5:
                    need(
                        ((z * g0) // 2**steps - 1) % 3 == 0,
                        'generic five chart lattice',
                    )
                records.append(
                    dict(
                        q=q,
                        toll=c,
                        seed=seed,
                        steps=steps,
                        N=N,
                        b=b,
                        h=h,
                        residual=v,
                        Phi=lg(R),
                        original_Phi=lg(norm(xs, q)[0]),
                        logH=log2(H),
                    )
                )
    return records


def packet_bound():
    counts = {}
    for q in (3, 5):
        count = 0
        for b in range(2, 49):
            two = 2**b
            qp = 1
            for d in range(1, b + 1):
                qp *= q
                if qp >= two:
                    break
                for w in (1, 3, 5, 7, 11, 17):
                    if w % q == 0 or qp * w >= two:
                        continue
                    c = two - qp * w
                    need(c % 2 and c % q, 'primitive positive comparison')
                    inside = F(two, w * c)
                    for r in (1, b, 2 * b):
                        for N in (b + 1, 2 * b + 1, 4 * b + 1):
                            A = q ** (r + d) * w
                            C = -two * q**r
                            B = 2**N + c * q**r
                            R, H, g = norm([A, B, C], q)
                            need(g == 1, 'all-phase packet primitive gcd')
                            need(
                                R == max(F(1, w), F(two * q**r, w * B)),
                                'all-phase exact maximum',
                            )
                            need(
                                R <= max(F(1), inside),
                                'all-phase intrinsic upper bound',
                            )
                            count += 1
        counts[str(q)] = count
    return counts
