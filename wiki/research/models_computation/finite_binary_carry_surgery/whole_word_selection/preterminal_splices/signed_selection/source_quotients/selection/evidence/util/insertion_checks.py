"""Author checks for the source-arc, signed-deletion and zero-window attacks."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import combinations
from math import gcd, prod
from pathlib import Path
import json
import random
import sys
from .insertion_arcs import data, fixed, phases
from . import core, counting, coupling, insertion_arcs

def general_certificate(w, d, n, slots):
    """Repeated locations are allowed; slot order is literal temporal order."""
    xs = phases(w, d)
    source = w * n
    p = len(w)
    blocks = [data(u) for _, u in slots]
    W, loc = ([], 0)
    for c, u in slots:
        W += source[loc:c]
        W += u
        loc = c
    W += source[loc:]
    A, S, Q = data(W)
    Dt = Q - A
    N = F(0)
    for j, (c, u) in enumerate(slots):
        a, s, q = blocks[j]
        H = (q - a) * xs[c % p] - d * s
        kap = prod((t[2] for t in blocks[:j])) * prod((t[0] for t in blocks[j + 1:])) * 2 ** c * 3 ** sum(source[c:])
        N += kap * H
    ys = phases(W, d)
    if not Dt * (xs[0] - ys[0]) == N:
        raise AssertionError('Dt * (xs[0] - ys[0]) == N')
    Aw, _, Qw = data(w)
    if not Dt == Qw ** n * prod((t[2] for t in blocks)) - Aw ** n * prod((t[0] for t in blocks)):
        raise AssertionError('Dt == Qw ** n * prod((t[2] for t in blocks)) - Aw ** n * prod((t[0] for t in blocks))')
    if not gcd(Qw - Aw, Dt) == gcd(Qw - Aw, prod((t[2] for t in blocks)) - prod((t[0] for t in blocks))):
        raise AssertionError('gcd(Qw - Aw, Dt) == gcd(Qw - Aw, prod((t[2] for t in blocks)) - prod((t[0] for t in blocks)))')
    if all((x.denominator == 1 for x in xs)):
        if not N.denominator == 1:
            raise AssertionError('N.denominator == 1')
        if not (int(N) % Dt == 0) == (ys[0].denominator == 1):
            raise AssertionError('(int(N) % Dt == 0) == (ys[0].denominator == 1)')
    if ys[0].denominator == 1:
        if not all((y.denominator == 1 and y.numerator % 2 == bit for y, bit in zip(ys, W))):
            raise AssertionError('all((y.denominator == 1 and y.numerator % 2 == bit for y, bit in zip(ys, W)))')
    return dict(N=str(N), D=Dt, word=''.join(map(str, W)), start=str(ys[0]))

def certificate_checks():
    rng = random.Random(9387)
    count = 0
    for word, d in [('11100', 235), ('0101011011011', 233), ('11100', 1), ('1100', 1), ('11010101', 13)]:
        w = list(map(int, word))
        for _ in range(80):
            n = rng.randrange(1, 4)
            cs = sorted(rng.choices(range(1, n * len(w) + 1), k=rng.randrange(1, 5)))
            slots = []
            for c in cs:
                t, a = (rng.randrange(len(w)), rng.randrange(1, len(w) + 1))
                u = [w[(t + j) % len(w)] for j in range(a)]
                slots.append((c, u))
            general_certificate(w, d, n, slots)
            count += 1
    literal = general_certificate([1, 1, 1, 0, 0], 235, 1, [(4, [0, 1])])
    if not (literal['word'] == '1110010' and literal['start'] == '445'):
        raise AssertionError("literal['word'] == '1110010' and literal['start'] == '445'")
    rows = insertion_arcs.main()
    examples = []
    for row in rows:
        if not row['witness']:
            continue
        v = row['witness']
        w = list(map(int, row['w']))
        i = v['start'][0]
        w = w[i:] + w[:i]
        slots = [(c, list(map(int, u))) for c, u in v['insertions']]
        cert = general_certificate(w, row['d'], v['source_letters'] // len(w), slots)
        if not (cert['word'] == v['word'] and cert['start'] == str(v['start'][1])):
            raise AssertionError("cert['word'] == v['word'] and cert['start'] == str(v['start'][1])")
        cost = core.splice_cost(row['w'], row['d'], v['phases'])
        examples.append(dict(d=row['d'], certificate=cert, cost=cost))
    return dict(random_checks=count, offset235=literal, graph_certificates=examples)

def deletion_check():
    d = 13
    w = '11010101'
    U = '101'
    R = '10101'
    x = list(map(int, core.orbit(w, d)))
    y = list(map(int, core.orbit(U + R, d)))
    if not x == [431, 653, 986, 493, 746, 373, 566, 283]:
        raise AssertionError('x == [431, 653, 986, 493, 746, 373, 566, 283]')
    if not y == [485, 734, 367, 557, 842, 421, 638, 319]:
        raise AssertionError('y == [485, 734, 367, 557, 842, 421, 638, 319]')
    A, S, Q = core.affine(U)
    a, s, q = core.affine(R)
    Delta = q * Q - a * A
    J = Q * x[3] - A * x[0] - d * S
    h = F(J, Delta)
    if not (Delta, J, h) == (13, -26, -2):
        raise AssertionError('(Delta, J, h) == (13, -26, -2)')
    deficit = x[3] - y[3]
    if not (deficit == -64 and deficit % 2 ** len(R) == 0):
        raise AssertionError('deficit == -64 and deficit % 2 ** len(R) == 0')
    if not 2 ** len(R) <= abs(deficit) < max(x):
        raise AssertionError('2 ** len(R) <= abs(deficit) < max(x)')
    if not (max(y) < max(x) and min(y) > 3 * d):
        raise AssertionError('max(y) < max(x) and min(y) > 3 * d')
    with localcontext() as ctx:
        ctx.prec = 60
        D = Decimal
        bound = D(d) * (1 + D(5) / 8 * (D(max(x)).ln() / D(2).ln())) / (3 * (D(4) / 3).ln())
        if not D(min(y)) > bound:
            raise AssertionError('D(min(y)) > bound')
    if not core.affine(w[:3])[:1] == core.affine(U)[:1]:
        raise AssertionError('core.affine(w[:3])[:1] == core.affine(U)[:1]')
    if not (len(w[:3]) == len(U) and w[:3].count('1') == U.count('1')):
        raise AssertionError("len(w[:3]) == len(U) and w[:3].count('1') == U.count('1')")
    native_seed = core.seed_cost(U, d)
    unit_seed = core.seed_cost(U, 1)
    if not (native_seed['e'] == 12 and unit_seed['e'] == 10):
        raise AssertionError("native_seed['e'] == 12 and unit_seed['e'] == 10")
    seeds = []
    for dd, sc in [(d, native_seed), (1, unit_seed)]:
        z = (2 ** sc['e'] - dd * S) // A
        path = [z]
        for e in U:
            if not z % 2 == int(e):
                raise AssertionError('z % 2 == int(e)')
            z = (3 * z + dd) // 2 if e == '1' else z // 2
            path.append(z)
        seeds.append(dict(d=dd, phases=path, max=max(path)))
    return dict(source=x, target=y, Delta=Delta, J=J, h=str(h), retained_length=len(R), retained_deficit=deficit, false_log_bound=str(bound), native_seed=native_seed, unit_seed=unit_seed, seed_phases=seeds)

def zero_window():
    out = []
    for p, k in [(5, 3), (8, 5), (13, 8), (16, 10), (20, 12), (3, 2), (11, 7)]:
        A, Q = (3 ** k, 2 ** p)
        D = Q - A
        total, zeros, min_keep, zero_keep, anchored_keep = (0, 0, 0, 0, 0)
        for positions in combinations(range(p), k):
            w = [0] * p
            for t in positions:
                w[t] = 1
            _, S, _ = data(w)
            cyc = []
            cur = S
            for e in w:
                cyc.append(cur)
                num = 3 ** e * cur + e * D
                if not num % 2 == 0:
                    raise AssertionError('num % 2 == 0')
                cur = num // 2
            if not cur == S:
                raise AssertionError('cur == S')
            mn = min(cyc)
            keep = 3 * mn < k * Q
            total += 1
            is_zero = S % abs(D) == 0
            zeros += is_zero
            min_keep += keep
            zero_keep += is_zero and keep
            anchored_keep += 3 * S < k * Q
            if D > 0:
                if not keep:
                    raise AssertionError('keep')
        out.append(dict(p=p, k=k, D=D, words=total, zero_words=zeros, minimum_window=min_keep, zeros_in_window=zero_keep, single_anchor_window=anchored_keep))
    if not out[-2]['zero_words'] == out[-2]['zeros_in_window'] == 3:
        raise AssertionError("out[-2]['zero_words'] == out[-2]['zeros_in_window'] == 3")
    if not out[-1]['zero_words'] == out[-1]['zeros_in_window'] == 11:
        raise AssertionError("out[-1]['zero_words'] == out[-1]['zeros_in_window'] == 11")
    return out

def main():
    core.foundations()
    counting.insertion()
    coupling.main()
    result = dict(certificates=certificate_checks(), deletion=deletion_check(), zero_window=zero_window(), controls='all retained checks passed')
    return result
    small = dict(random_certificates=result['certificates']['random_checks'], deletion=result['deletion'], zero_window=result['zero_window'], graph_costs=[dict(d=r['d'], p=r['cost']['p'], k=r['cost']['k'], native_e=r['cost']['seed_native']['e'], unit_e=r['cost']['seed_unit']['e']) for r in result['certificates']['graph_certificates']], controls=result['controls'])
    print(json.dumps(small, indent=2))
