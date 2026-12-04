"""Zero-fibre reduction versus actual small-norm selection, exact tests."""

from fractions import Fraction as Q
import json, math
from residual_helpers import source, vals, forms, EV
from signed_cuts import data
from checks import require

ROOT = EV / 'assets'


def determinant(a):
    a = [list(row) for row in a]
    n = len(a)
    old = 1
    sign = 1
    if not n:
        return 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                value = p * a[i][j] - a[i][k] * a[k][j]
                require(value % old == 0, 'Bareiss exact division')
                a[i][j] = value // old
            a[i][k] = 0
        old = p
    return sign * a[-1][-1]


def minors(w, p=3, c=1):
    D, ns, _ = source(w, p, c)
    K = len(w)
    B = [[0] * (K + 1) for _ in w]
    for i, e in enumerate(w):
        B[i][i] -= p
        B[i][(i + 1) % K] += 1 << e
        B[i][-1] -= c
    cs = []
    for j in range(K + 1):
        cs.append((-1) ** j * determinant([row[:j] + row[j + 1 :] for row in B]))
    sign = 1 if cs[-1] > 0 else -1
    cs = [sign * z for z in cs]
    require(cs == ns[:K] + [D], 'native cofactor vector differs from source')
    g = math.gcd(*cs)
    return dict(word=w, p=p, c=c, D=D, g=g, cofactors=cs)


def brief(d):
    return dict(
        F=str(d['F']),
        M=str(d['M']),
        sigma=str(abs(d['F']) / d['M']),
        best=str(min(d['costs']) / d['M']),
        coherent=d['coherent'],
    )


def run():
    w = [1, 1, 2, 2, 2]
    D, ns, ls = source(w)
    bad = [(-166, 'x0'), (109, 'x1')]
    reduced = [(1, 'x3'), (2, 'q0'), (-2, 'x0')]
    db = data(w, bad)
    dr = data(w, reduced)
    require(db['F'] == dr['F'] == Q(1, 13), 'zero-fibre reduction changes value')
    require(min(dr['costs']) > 1, 'reduced single cut succeeds')
    lam = Q(3 ** len(w), 1 << sum(w))
    wind = []
    for n in range(4):
        costs = [abs(z * lam**n) + abs(dr['F'] - z * lam**n) for z in dr['zs']]
        wind.append(str(min(costs)))
    require(
        Q(wind[0]) > 1 and Q(wind[1]) > 1 and Q(wind[2]) < 1,
        'two-winding repair threshold',
    )
    require(Q(512) * dr['F'] == 9 * dr['xs'][1] - 259, 'best cut affine identity')
    require(
        Q(1 << 25) * dr['F'] == 531441 * dr['xs'][1] - 15038203,
        'two-winding integer coefficients',
    )
    literal = [(45114609, 'x0'), (-29544965, 'x1')]
    require(
        sum(c * Q(ns[ls.index(lab)], D) for c, lab in literal) == Q(1 << 25) * dr['F'],
        'wound literal unit substitution',
    )
    small_even = [(-1, 'x0'), (2, 'x1'), (-1, 'x3'), (-2, 'q0')]
    require(sum(c for c, _ in small_even) % 2 == 0, 'small residual parity')
    require(
        sum(c * Q(ns[ls.index(lab)], D) for c, lab in small_even) == Q(12, 13),
        'small residual exact value',
    )
    inflations = []
    for t in (0, 1, 2, 10, 100):
        terms = [(-166 + 431 * t, 'x0'), (109 - 283 * t, 'x1')]
        d = data(w, terms)
        require(d['F'] == Q(1, 13), 'kernel addition changes F')
        require(sum(c for c, _ in terms) % 2, 'kernel addition changes oddness')
        require(not d['coherent'], 'inflation has coherent cut')
        inflations.append(dict(t=t, terms=terms, **brief(d)))
    # Exact nonzero slopes prove every cut cost diverges along this zero fibre.
    d0 = data(w, bad)
    d1 = data(w, [(265, 'x0'), (-174, 'x1')])
    slopes = [b - a for a, b in zip(d0['zs'], d1['zs'])]
    require(all(slopes), 'some cut is insensitive to zero-fibre displacement')
    found = None
    tested = 0
    successes = 0
    for terms0 in forms(len(w)):
        N = sum(c * ns[i] for c, i in terms0)
        a, b, s = vals(N)
        if s >= D:
            continue
        successes += 1
        terms = [(c, ls[i]) for c, i in terms0]
        d = data(w, terms)
        tested += 1
        if min(d['costs']) >= d['M']:
            found = dict(terms=terms, **brief(d))
            break
    print('REDUCE', brief(db), 'to', brief(dr), 'winding', wind, flush=True)
    print(
        'ROTATION-ONLY bounded counterexample',
        found,
        'successes',
        successes,
        flush=True,
    )
    native = [
        ('fiveword', w, 3, 1),
        ('minus5', [1, 2], 3, -1),
        ('minus17', [1, 1, 1, 2, 1, 1, 4], 3, -1),
        ('plus13', [1, 1, 5], 5, 1),
        ('plus17', [1, 3, 3], 5, 1),
        ('terminal', [2], 3, 1),
        ('terminal3', [2, 2, 2], 3, 1),
        (
            'original',
            json.loads((EV / 'assets/local_word.json').read_text())[0]['word'],
            3,
            1,
        ),
    ]
    mr = []
    for name, w, p, c in native:
        r = minors(w, p, c)
        r['name'] = name
        mr.append(r)
        print('COFACTORS', name, 'D', r['D'], 'g', r['g'], flush=True)
    controls = []
    for name, w, p, c in native[1:-1]:
        D, nn, ll = source(w, p, c)
        tested = 0
        zero = 0
        candidates = list(forms(len(nn)))
        candidates.extend(
            ((1, i), (-1, j)) for i in range(len(nn)) for j in range(i + 1, len(nn))
        )
        for vv in candidates:
            N = sum(a * nn[i] for a, i in vv)
            if not N:
                zero += 1
                continue
            d = data(w, [(a, ll[i]) for a, i in vv], p, c)
            require(abs(d['F']) >= d['M'], 'native nonzero norm below one')
            require(min(d['costs']) >= d['M'], 'native nonzero cut DDC')
            tested += 1
        controls.append(dict(name=name, nonzero=tested, zero=zero))
        print('NATIVE FULL-LIST', name, 'nonzero', tested, 'zero', zero, flush=True)
    out = dict(
        word=[1, 1, 2, 2, 2],
        bad=dict(terms=bad, **brief(db)),
        reduced=dict(terms=reduced, **brief(dr)),
        wind=wind,
        inflations=inflations,
        slopes=[str(x) for x in slopes],
        rotation_only_counterexample=found,
        winding_literal=dict(
            terms=literal,
            mass=sum(abs(c) for c, _ in literal),
            height=max(abs(c) for c, _ in literal),
            support=len(literal),
        ),
        small_even=small_even,
        minors=mr,
        native_controls=controls,
    )
    print(
        'VERIFIED zero-fibre reduction, affine winding, and cofactor index', flush=True
    )
    return out
