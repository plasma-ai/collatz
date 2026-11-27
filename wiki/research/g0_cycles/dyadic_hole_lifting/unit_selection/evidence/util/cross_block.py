"""Exact block compression and canonical-reachable padding first tests.

Author evidence. This does not prove uniform strict selection.
"""

from fractions import Fraction as F
from math import gcd, lcm
from .common import data, canonical, value
from .common import need, strip, reconstruct
from .common import QUADS, zero_vector


def norm(z):
    need(z != 0, 'nonzero norm input')
    return F(strip(z.numerator), strip(z.denominator))


def combine(a, b, scalar=1):
    c = dict(a)
    for i, v in b.items():
        c[i] = c.get(i, 0) + scalar * v
    return {i: v for i, v in c.items() if v}


def cyclic_blocks(w):
    K = len(w)
    starts = [i for i in range(K) if w[i] != w[(i - 1) % K]]
    if not starts:
        return [(0, K, w[0])]
    return [
        (i, (starts[(j + 1) % len(starts)] - i) % K, w[i]) for j, i in enumerate(starts)
    ]


def compress(b, w, xs, q=3):
    """Odd-coordinate, zero-sum compression; does not promise annular balance."""
    K = len(w)
    out = {}
    for i, r, a in cyclic_blocks(w):
        rho = F(q, 1 << a)
        B = F(0)
        for j in range(r):
            v = b.get((i + j) % K, 0)
            out[i] = out.get(i, 0) + v * (1 - B)
            out[(i + 1) % K] = out.get((i + 1) % K, 0) + v * B
            B = 1 + rho * B
    out = {i: v for i, v in out.items() if v}
    den = lcm(*(v.denominator for v in out.values())) if out else 1
    need(den & den - 1 == 0, 'compression denominator is a power of two')
    out = {i: int(v * den) for i, v in out.items()}
    need(sum(out.values()) == den * sum(b.values()), 'coefficient sum preserved')
    old = sum((v * xs[i] for i, v in b.items()))
    new = sum((v * xs[i] for i, v in out.items()))
    need(new == den * old, 'value preserved up to a power of two')
    return (out, den)


def annular_lift(b, w, xs, ls):
    """Correct the annular defect with a literal two-exponent-one zero."""
    K = len(w)
    i = next((i for i in range(K) if w[i] == w[(i + 1) % K] == 1))
    Z = {i: 3, (i + 1) % K: -5, (i + 2) % K: 2}
    need(sum((v * xs[j] for j, v in Z.items())) == 0, 'literal two-row zero')
    moment = sum((F(v, ls[j]) for j, v in Z.items()))
    need(moment and norm(moment) == 1, 'unit annular moment of the zero relation')
    defect = sum((F(v, ls[j]) for j, v in b.items()))
    theta = -defect / moment
    odd = combine(b, Z, theta)
    den = lcm(*(F(v, ls[j]).denominator for j, v in odd.items()))
    need(strip(den) == 1, 'only two-prime-unit clearing is needed')
    ann = {j: int(F(v, ls[j]) * den) for j, v in odd.items()}
    need(
        sum(ann.values()) == 0 and sum((v * ls[j] for j, v in ann.items())) == 0,
        'both exact annular kernel equations',
    )
    old = sum((v * xs[j] for j, v in b.items()))
    new = sum((v * ls[j] * xs[j] for j, v in ann.items()))
    need(
        new == den * old and (not old or norm(new) == norm(old)),
        'annular correction preserves nonzero value and norm',
    )
    g = gcd(*ann.values()) if ann else 0
    if g:
        ann = {j: v // g for j, v in ann.items()}
    return (
        ann,
        {
            'zero_indices': list(Z),
            'moment': str(moment),
            'defect': str(defect),
            'theta': str(theta),
            'clearing_unit': str(den),
            'primitive_divisor': str(g),
        },
    )


def block_checks(w, xs, q=3):
    checked = 0
    aa = set()
    for i, r, a in cyclic_blocks(w):
        aa.add(a)
        rho = F(q, 1 << a)
        delta = xs[(i + 1) % len(w)] - xs[i]
        B = F(0)
        for j in range(r + 1):
            need(
                xs[(i + j) % len(w)] == xs[i] + B * delta,
                'all-exponent constant-block identity',
            )
            need(B.denominator & B.denominator - 1 == 0, 'dyadic block coefficient')
            if j and B and delta:
                need(norm(B * delta) >= norm(delta), 'adjacent pair lower bound')
            B = 1 + rho * B
            checked += 1
    return {
        'blocks': len(cyclic_blocks(w)),
        'rows_checked': checked,
        'exponents': sorted(aa),
    }


def bezout(a, b):
    old_r, r, old_s, s, old_t, t = (abs(a), abs(b), 1, 0, 0, 1)
    while r:
        q = old_r // r
        old_r, r = (r, old_r - q * r)
        old_s, s = (s, old_s - q * s)
        old_t, t = (t, old_t - q * t)
    return (old_r, old_s * (1 if a >= 0 else -1), old_t * (1 if b >= 0 else -1))


def exact_pair_gcd(ns):
    G = 0
    c = {}
    for i in range(1, len(ns)):
        v = ns[i] - ns[0]
        H, p, q = bezout(G, v)
        c = {j: p * x for j, x in c.items()}
        c = combine(c, {i: 1, 0: -1}, q)
        G = H
    need(sum(c.values()) == 0 and value(c, ns) == G, 'Bezout zero-sum lift')
    need(gcd(*c.values()) == 1, 'minimum positive generator has primitive coefficients')
    return (G, c)


def certificate_free_segment(A, B, d, delta):
    """Prove no three consecutive forbidden points on an integer line.

    Among three consecutive A+tB, one has 2,3-part at most twice that
    of gcd(A,B). Therefore a forbidden triple must meet one short real
    interval, tested here exactly. Endpoints must be nonzero noncertificates.
    """

    def bad(t):
        z = A + t * B
        return not z or strip(z) < d

    if bad(0) or bad(delta):
        return None
    need(B and strip(B) >= d, 'canonical increment is a noncertificate')
    g = gcd(A, B)
    unit = g // strip(g)
    bound = 2 * unit * d
    need(unit * d <= abs(B), 'danger interval radius at most two')
    lo, hi = sorted((0, delta))
    root = -A // B
    danger = [
        t for t in range(root - 3, root + 4) if lo <= t <= hi and abs(A + t * B) < bound
    ]
    starts = sorted(
        {t - j for t in danger for j in range(3) if lo <= t - j and t - j + 2 <= hi}
    )
    if any((all((bad(t + j) for j in range(3))) for t in starts)):
        return None
    return {
        'unit_gcd': str(unit),
        'danger_indices': [str(t) for t in danger],
        'tested_triple_starts': [str(t) for t in starts],
        'end_norms': [str(F(strip(A), d)), str(F(strip(A + delta * B), d))],
    }


def reach_padding():
    """Compressed proof of a finite short-addition path, not a huge enumeration."""
    w, d, ns, ts, ls, un = data('W1')
    p, q = (ts.index(0), ts.index(1))

    def basis(k):
        c = {p: 2 - ls[k], q: ls[k] - 1, k: -1}
        c = {i: v for i, v in c.items() if v}
        R = canonical((p, q, k), ls, un)
        need(
            c == R or c == {i: -v for i, v in R.items() if v}, 'canonical anchor basis'
        )
        return c

    base = {1: 3, 2: 1, 3: -4}
    L = max(2, max(ls))
    V = 3 * L * max(un)
    B = 18 * V
    m = B.bit_length() + 1
    C = {i: 6**m * v for i, v in base.items()}
    for quad in QUADS:
        C = combine(C, zero_vector(quad, ls, un))
    need(p not in C and q not in C, 'target omits the global anchors')
    need(C[8] == 9 and C[10] == -8, 'coprime protected target coordinates')
    need(value(C, un) == -(6**m) * (1 << 127) * d, 'retained padded value')
    target = {k: -v for k, v in C.items()}
    for r in range(len(w)):
        if r in C or r in (p, q) or ls[r] <= 2:
            continue
        current = basis(r)
        current_free = {r: 1}
        segments = []
        assignments = [(8, target[8]), (10, target[10])]
        assignments += [(k, target[k]) for k in sorted(target) if k not in (8, 10)]
        assignments += [(r, 0)]
        success = True
        for number, (k, stop) in enumerate(assignments):
            start = current_free.get(k, 0)
            R = basis(k)
            need(
                ls[k] > 2 and R.get(p, 0) and R.get(q, 0),
                'each changed direction has both anchors in its support',
            )
            delta = stop - start
            end = combine(current, R, delta)
            final = number == len(assignments) - 1
            roots = set()
            for v, step in (
                (current.get(p, 0), R.get(p, 0)),
                (current.get(q, 0), R.get(q, 0)),
                (value(current, un), value(R, un)),
            ):
                if step == 0:
                    if v == 0:
                        success = False
                        break
                elif -v % step == 0:
                    t = -v // step
                    if min(0, delta) <= t <= max(0, delta):
                        roots.add(t)
            if not success or 0 in roots or (delta in roots and (not final)):
                success = False
                break
            if final:
                need(value(end, un) != 0, 'nonzero endpoint')
                roots.discard(delta)
            roots = sorted(roots)
            runs = []
            for z in roots:
                if not runs or z > runs[-1][-1] + 1:
                    runs.append([z])
                else:
                    runs[-1].append(z)
            if any((len(run) >= 3 for run in runs)):
                success = False
                break
            if roots:
                success = False
                break
            noncertificate = certificate_free_segment(
                value(current, un), value(R, un), d, delta
            )
            if noncertificate is None:
                success = False
                break
            if number < 2:
                need(
                    current.get(r) == -1 and R.get(r, 0) == 0,
                    'unit free coordinate protects every early normalizer',
                )
            else:
                need(
                    current.get(8) == 9
                    and current.get(10) == -8
                    and (R.get(8, 0) == R.get(10, 0) == 0),
                    'coprime free coordinates protect every remaining normalizer',
                )
            need(gcd(*end.values()) == 1, 'primitive segment endpoint')
            segments.append(
                {
                    'free_index': k,
                    'from': str(start),
                    'to': str(stop),
                    'forbidden_offsets': [str(z) for z in roots],
                    'noncertificate_path': noncertificate,
                }
            )
            current, current_free[k] = (end, stop)
        if success:
            need(current == C, 'exact target reached by the compressed path')
            need(strip(value(current, un)) == d, 'norm-one reachable target')
            return {
                'anchors': [p, q],
                'seed_index': r,
                'seed': basis(r),
                'm': m,
                'segments': segments,
                'protected_coordinates': {'8': 9, '10': -8},
                'total_unit_distance': str(
                    sum((abs(int(s['to']) - int(s['from'])) for s in segments))
                ),
                'zero_values_on_path': False,
                'normalizers': [1],
                'noncertificate_path': True,
                'maximum_added_multiplier': 3,
            }
    raise ArithmeticError('no valid exact segmented path found')


def controls():
    out = []
    for q, c, seed in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        n = seed
        ns, w = ([], [])
        while n not in ns:
            ns.append(n)
            m = q * n + c
            a = (m & -m).bit_length() - 1
            w.append(a)
            n = m >> a
        need(n == seed, 'named integer control closes')
        xs, d, nums = reconstruct(w, q, c)
        need(d == 1 and nums == ns, 'control reconstruction')
        G, b = exact_pair_gcd(ns)
        bc, den = compress(b, w, xs, q)
        need(
            norm(sum((v * xs[i] for i, v in bc.items()))) == F(strip(G)),
            'control norm preserved and not below one',
        )
        out.append(
            {
                'q': q,
                'c': c,
                'seed': seed,
                'states': ns,
                'word': w,
                'minimum_zero_sum_norm': strip(G),
                'block': block_checks(w, xs, q),
            }
        )
    return out


def run():
    results = {
        'words': [],
        'controls': controls(),
        'reachable_padding': reach_padding(),
    }
    for name in ('W1', 'W2'):
        w, d, ns, ts, ls, un = data(name)
        xs = [F(n, d) for n in ns]
        G, b = exact_pair_gcd(ns)
        compressed, den = compress(b, w, xs)
        z = F(value(b, ns), d)
        zc = F(value(compressed, ns), d)
        need(z and zc and (norm(z) == norm(zc) == F(strip(G), d)), 'exact optimum lift')
        cert = (
            {0: 3, 1: -7, 2: -2, 5: 6}
            if name == 'W1'
            else {0: -14, 4: 31, 1: -1, 10: -16}
        )
        odd = {i: v * ls[i] for i, v in cert.items()}
        reduced, scale = compress(odd, w, xs)
        annular_sum = sum((F(v, ls[i]) for i, v in reduced.items()))
        need(sum((F(v, ls[i]) for i, v in odd.items())) == 0, 'original annular kernel')
        lifted, correction = annular_lift(reduced, w, xs, ls)
        need(
            norm(F(value(lifted, un), d)) <= norm(F(value(cert, un), d)),
            'the repaired annular certificate remains strict',
        )
        optimal_annular, optimal_correction = annular_lift(compressed, w, xs, ls)
        need(
            norm(F(value(optimal_annular, un), d)) == F(strip(G), d),
            'optimal odd value has an admissible annular representative',
        )
        nonmonotone = []
        if name == 'W2':
            for c0 in (
                {1: -3, 7: 29, 9: 1, 12: -61, 16: 34},
                {1: 3, 7: -29, 9: 4, 12: 40, 16: -34, 25: 16},
                {1: 9, 7: -94, 9: 27, 12: 120, 16: -110, 25: 48},
            ):
                odd0 = {j: v * ls[j] for j, v in c0.items()}
                bc, dd = compress(odd0, w, xs)
                ac, cc = annular_lift(bc, w, xs, ls)
                need(
                    value(ac, un)
                    and norm(F(value(ac, un), d)) <= norm(F(value(c0, un), d)),
                    'uphill escape vectors retain valid annular representatives',
                )
                nonmonotone.append(
                    {
                        'original_norm': str(norm(F(value(c0, un), d))),
                        'representative_norm': str(norm(F(value(ac, un), d))),
                    }
                )
        results['words'].append(
            {
                'name': name,
                'block': block_checks(w, xs),
                'gcd': G,
                'denominator': str(d),
                'gcd_lift_support': len(b),
                'compressed_support': len(compressed),
                'gcd_lift': {str(k): str(v) for k, v in b.items()},
                'compressed_lift': {str(k): str(v) for k, v in compressed.items()},
                'compressed_certificate': {str(k): str(v) for k, v in reduced.items()},
                'repaired_certificate': {str(k): str(v) for k, v in lifted.items()},
                'correction': correction,
                'optimal_annular_lift': {
                    str(k): str(v) for k, v in optimal_annular.items()
                },
                'optimal_correction': optimal_correction,
                'uphill_escape': nonmonotone,
                'compression_scale': str(scale),
                'annular_balance_after_compression': str(annular_sum),
            }
        )
    tests = []
    for a in (3, 4, 5, 7):
        s = 3
        r = 1
        while 1 << r + 1 + a * s > 3 ** (r + 1 + s):
            r += 1
        w = [1] * r + [a] * s
        xs, d, ns = reconstruct(w)
        tests.append(
            {
                'a': a,
                'word_runs': [[1, r], [a, s]],
                'minimum': str(min(xs)),
                'block': block_checks(w, xs),
            }
        )
    results['larger_exponent_tests'] = tests
    need(
        all((0 < strip(-6 + 7 * t) < 5 for t in range(3))), 'three-certificate control'
    )
    need(
        certificate_free_segment(-6, 7, 5, 3) is None,
        'control is not certified as a path',
    )
    return results
