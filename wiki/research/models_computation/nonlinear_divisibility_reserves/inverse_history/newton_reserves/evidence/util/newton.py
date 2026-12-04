"""First tests of Newton carry reserves on literal 9/8 paths and q=2 controls.

No census proves a universal inequality. Finite words are synthesized exactly
to test carry growth, positive correction, and normalized integer payment.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from util.normal_form import arc_cylinder, arc_step, block, original, replay, require


def differences(xs):
    row = list(xs)
    ans = []
    while row:
        ans.append(row[0])
        row = [b - a for a, b in zip(row, row[1:])]
    return ans


def inverse_root(p, q, K, e):
    """The unique positive predecessor strictly decreases q*K-e."""
    rev = []
    while True:
        cand = []
        for ep in (0, 1):
            num = q * K - e + ep
            if num % p == 0 and num // p >= 1:
                cand.append((num // p, ep))
        require(len(cand) <= 1, 'inverse uniqueness')
        if not cand:
            break
        prev = cand[0]
        require(q * prev[0] - prev[1] < q * K - e, 'inverse decrease')
        rev.append((K, e))
        K, e = prev
    return [(K, e)] + list(reversed(rev))


def full_path(p, q, K, e, cap=1000):
    path = inverse_root(p, q, K, e)
    while len(path) < cap:
        nx = arc_step(p, q, *path[-1])
        if nx is None:
            return path
        path.append(nx)
    raise ValueError('test cap reached; no termination conclusion')


def ceiling(x):
    return (x.numerator + x.denominator - 1) // x.denominator


def evaluate(path, q):
    K = [v[0] for v in path]
    es = [v[1] for v in path]
    A = differences(K)
    c = differences([ep - e for e, ep in zip(es, es[1:])])
    weighted = K[0]
    for m, cm in enumerate(c):
        require(q * A[m + 1] == A[m] + cm, 'Newton recurrence')
        require(abs(cm) <= 2**m, 'binary difference bound')
        require(weighted == q**m * A[m], 'carry invariant')
        weighted += cm * q**m
    require(weighted == q ** (len(A) - 1) * A[-1], 'final carry')
    V = [F(abs(a) + 2**m, q**m) for m, a in enumerate(A)]
    rho = F(2 * q + 1, q * q)
    for v, vp in zip(V, V[1:]):
        require(vp <= rho * v, 'normalized contraction')
    root = K[0]
    ranks = [ceiling(root * v) - 1 for v in V]
    failures = [i for i, (a, b) in enumerate(zip(ranks, ranks[1:])) if a <= b]
    return A, c, V, ranks, failures


def run():
    out = {'alternating': [], 'root_scaled_failures': []}
    for q in (2, 8):
        p = q + 1
        for length in (8, 16, 32, 64, 128):
            es = tuple(j % 2 for j in range(length + 2))
            Ks = arc_cylinder(p, q, es)
            modulus = q ** (len(es) - 1)
            base = Ks[0]
            for lift in range(p):
                source = base + lift * modulus
                if inverse_root(p, q, source, es[0]) == [(source, es[0])]:
                    Ks = [source]
                    for e, ep in zip(es, es[1:]):
                        nx = arc_step(p, q, Ks[-1], e)
                        require(
                            nx is not None and nx[1] == ep, 'root lift preserves word'
                        )
                        Ks.append(nx[0])
                    break
            else:
                raise ValueError('root lift was not found')
            path = list(zip(Ks, es))
            A, c, V, ranks, bad = evaluate(path, q)
            require(
                all(cm == (-2) ** m for m, cm in enumerate(c)), 'alternating transform'
            )
            if q == 8:
                for j in range(length + 1):
                    n, np = (
                        original('nine', Ks[j], es[j]),
                        original('nine', Ks[j + 1], es[j + 1]),
                    )
                    require(
                        replay(n, block('nine', es[j])) == np, 'native alternating path'
                    )
            h = Ks[0].bit_length()
            poly = [int(100 * h * h * v) for v in V]
            creation = []
            for i, (a, ap) in enumerate(zip(A, A[1:])):
                # 9/8 signed history clock loses at most 100 on one edge.
                if ap * ap - a * a > 100:
                    creation.append(i)
            if q == 8 and length >= 16:
                require(bool(creation), 'retained positive-square failure')
                require(poly[-4:] == [0, 0, 0, 0], 'retained polynomial-credit failure')
            out['alternating'].append(
                {
                    'q': q,
                    'length': length + 1,
                    'source_K': Ks[0],
                    'source_bits': h,
                    'last_carries': A[-4:],
                    'last_poly_scaled_ranks': poly[-4:],
                    'positive_square_creation_indices': creation[-4:],
                    'last_root_scaled_ranks': ranks[-4:],
                    'root_scaled_failed_edges': bad,
                }
            )

    # Root-weighted repair on every short bit cylinder, including actual incoming
    # history. This is a first test of a specified formula, not a larger census.
    checked = 0
    roots = set()
    for size in range(2, 13):
        for es in product((0, 1), repeat=size):
            K = arc_cylinder(9, 8, es)[0]
            path = full_path(9, 8, K, es[0])
            key = path[0]
            if key in roots:
                continue
            roots.add(key)
            A, c, V, ranks, bad = evaluate(path, 8)
            for j in range(len(path) - 1):
                n, np = original('nine', *path[j]), original('nine', *path[j + 1])
                require(
                    replay(n, block('nine', path[j][1])) == np, 'native tested path'
                )
                checked += 1
            if bad:
                out['root_scaled_failures'].append(
                    {
                        'root_K_e': path[0],
                        'K_e_path': path,
                        'carries': A,
                        'rank_values': ranks,
                        'failed_edges': bad,
                        'normalized_values': [str(x) for x in V],
                    }
                )
                if len(out['root_scaled_failures']) >= 4:
                    break
        if len(out['root_scaled_failures']) >= 4:
            break
    out['root_scaled_checked'] = {'roots': len(roots), 'literal_edges': checked}
    require(
        out['root_scaled_failures'][0]['root_K_e'] == (7, 0),
        'retained minimal root witness',
    )
    require(
        out['root_scaled_failures'][0]['rank_values'] == [55, 2, 0, 0],
        'retained ceiling-rank failure',
    )

    # q=2 has genuinely infinite paths. No natural rank is inferred from its
    # normalized expression; rho=5/4 fails the contraction needed for q=8.
    ctrls = []
    for K0, e0 in ((1, 0), (1, 1), (7, 0), (17, 1)):
        path = [(K0, e0)]
        for _ in range(160):
            nx = arc_step(3, 2, *path[-1])
            require(nx is not None, 'q2 cannot exit')
            path.append(nx)
        A, c, V, ranks, bad = evaluate(path, 2)
        require(bool(bad), 'control must obstruct strict payment')
        ctrls.append(
            {
                'source': [K0, e0],
                'last_carries': A[-4:],
                'last_ranks': ranks[-4:],
                'nonpaying_edges': bad[:12],
            }
        )
    out['q2_controls'] = ctrls
    out['scope'] = (
        'Finite native tests only; no original or guarded global floor is proved.'
    )
    return out
