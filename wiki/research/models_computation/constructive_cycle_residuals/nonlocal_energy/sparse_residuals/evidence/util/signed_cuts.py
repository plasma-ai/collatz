"""Exact positive cut averages, jumps, and first counterexample tests."""

from fractions import Fraction as Q
from itertools import combinations, product
import json
from residual_helpers import source, vals, EV

ROOT = EV / 'assets'

from checks import require


def data(w, terms, p=3, offset=1):
    D, nums, labels = source(w, p, offset)
    xs = [Q(n, D) for n in nums[: len(w)]]
    K = len(w)
    u = [Q(0) for _ in w]
    c0 = Q(0)
    for coeff, label in terms:
        i = int(label[1:])
        if label[0] == 'x':
            u[i] += coeff
        else:
            k = 1
            while w[(i + k - 1) % K] == 1:
                k += 1
            u[i] += Q(coeff * (p - 2), 1 << k)
            c0 += Q(coeff * offset, 1 << k)
    F = sum((u[i] * xs[i] for i in range(K)), c0)
    require(F, 'zero supplied form')
    a, b, _ = vals(F.numerator, p)
    M = Q(2) ** a * Q(p) ** b
    # Denominators are prime to 2p for the original supplied literal form.
    require(F.denominator % 2 and F.denominator % p, 'unexpected denominator')
    lam = Q(p**K, 1 << sum(w))
    eps = 1 - lam
    alpha = Q(1)
    h = Q(0)
    for i in range(K):
        h += u[i] * alpha
        alpha *= Q(p, 1 << w[i])
    h0 = h
    zs = []
    cs = []
    rs = [Q(p * x, p * x + offset) for x in xs]
    for i, e in enumerate(w):
        z = h * xs[i]
        zs.append(z)
        cs.append(F - z)
        hn = Q(1 << e, p) * (h - eps * u[i])
        require(rs[i] * hn * xs[(i + 1) % K] == z - eps * u[i] * xs[i], 'jump identity')
        h = hn
    require(h == h0, 'cut does not close')
    ws = [1 - rs[(i - 1) % K] for i in range(K)]
    # The large-source common denominator in W is irrelevant.  The verified
    # local identities sum and telescope to the weighted identities exactly.
    # Retain rational bounds rather than expand a million-bit denominator.
    scale = 1 << 64
    Wlo = Q(sum((w * scale).__floor__() for w in ws), scale)
    Whi = Wlo + Q(K, scale)
    W = None
    if K <= 50:
        W = sum(ws)
        require(
            sum(w * z for w, z in zip(ws, zs)) == eps * (F - c0), 'weighted z identity'
        )
        require(
            sum(w * c for w, c in zip(ws, cs)) == (W - eps) * F + eps * c0,
            'weighted c identity',
        )
    costs = [abs(z) + abs(c) for z, c in zip(zs, cs)]
    coherent = [i for i, (z, c) in enumerate(zip(zs, cs)) if z * c >= 0]
    sign = 1 if F > 0 else -1
    T = max([Q(0)] + [sign * u[i] * xs[i] for i in range(K)])
    bound = max(abs(F), 2 * eps * T - abs(F))
    if offset > 0 and all(x > 0 for x in xs):
        require(0 < eps and all(0 < r < 1 for r in rs), 'positive weight domain')
        if W is not None:
            require(eps <= W, 'positive weight sum')
        if c0 == 0:
            require(min(costs) <= bound, 'jump bound fails')
            if not coherent:
                require(min(costs) < bound, 'strict jump bound fails')
            if eps * T <= abs(F):
                require(coherent, 'coherent cut criterion fails')
    return dict(
        F=F,
        M=M,
        xs=xs,
        u=u,
        c0=c0,
        eps=eps,
        W=(Wlo, Whi),
        zs=zs,
        cs=cs,
        costs=costs,
        coherent=coherent,
        bound=bound,
        T=T,
    )


def compact(name, w, terms, p=3, offset=1):
    d = data(w, terms, p, offset)
    return dict(
        name=name,
        word=w,
        terms=terms,
        p=p,
        offset=offset,
        F=str(d['F']),
        M=str(d['M']),
        sigma=str(abs(d['F']) / d['M']),
        eps=str(d['eps']),
        W_bounds=[str(x) for x in d['W']],
        constant=str(d['c0']),
        coherent=d['coherent'],
        best_cost=str(min(d['costs'])),
        bound=str(d['bound']),
        T=str(d['T']),
    )


def run():
    original = json.loads((EV / 'assets/local_word.json').read_text())[0]['word']
    mountain = json.loads((ROOT / 'mountain_word.json').read_text())['word']
    fixtures = [
        ('original', original, [(1, 'x13'), (1, 'x18'), (-1, 'x34')], 3, 1),
        ('mountain', mountain, [(1, 'q970'), (-1, 'x11'), (1, 'x968')], 3, 1),
        ('shadow20', [1, 2] * 19 + [1, 6], [(1, 'q2'), (-1, 'q0')], 3, 1),
        ('cal122', [1, 2, 2], [(1, 'x0'), (-2, 'x1')], 3, 1),
        ('cal113', [1, 1, 3], [(1, 'x0'), (-2, 'x1')], 3, 1),
        ('minus5', [1, 2], [(1, 'x0')], 3, -1),
        ('minus17', [1, 1, 1, 2, 1, 1, 4], [(1, 'x0')], 3, -1),
        ('plus13', [1, 1, 5], [(1, 'x0')], 5, 1),
        ('plus17', [1, 3, 3], [(1, 'x0')], 5, 1),
        ('terminal', [2], [(1, 'x0')], 3, 1),
        ('terminal3', [2, 2, 2], [(1, 'x0')], 3, 1),
    ]
    rows = []
    for args in fixtures:
        r = compact(*args)
        rows.append(r)
        print(
            r['name'],
            'sigma',
            float(Q(r['sigma'])),
            'coherent',
            len(r['coherent']),
            'best',
            float(Q(r['best_cost']) / Q(r['M'])),
            flush=True,
        )
    # Cheap pivotal counterexample test: positive thin source, no coherent cut.
    w = [1, 1, 2, 2, 2]
    D, ns, ls = source(w)
    require(min(ns[: len(w)]) > 5 * D, 'test source below ordinary height')
    found = None
    tested = 0
    for i, j in combinations(range(len(w)), 2):
        for a, b in [(1, -2), (2, -1)]:
            terms = [(a, f'x{i}'), (b, f'x{j}')]
            d = data(w, terms)
            tested += 1
            if not d['coherent']:
                found = compact('no_coherent_cut', w, terms)
                found['xs'] = [str(x) for x in d['xs']]
                found['zs'] = [str(z) for z in d['zs']]
                found['cs'] = [str(c) for c in d['cs']]
                rows.append(found)
                break
        if found:
            break
    print('NO-COHERENT bounded pair test', tested, 'found', found, flush=True)
    if found is None:
        # Exact Bezout pair, retaining odd coefficient sum and the original D.
        terms = [(-166, 'x0'), (109, 'x1')]
        d = data(w, terms)
        require(d['F'] == Q(1, 13), 'explicit small form')
        require(not d['coherent'], 'growing pair has a coherent cut')
        require(min(d['costs']) > 1, 'single-cut repair unexpectedly succeeds')
        found = compact('no_coherent_cut', w, terms)
        found['xs'] = [str(x) for x in d['xs']]
        found['zs'] = [str(z) for z in d['zs']]
        found['cs'] = [str(c) for c in d['cs']]
        rows.append(found)
        print('NO-COHERENT growing pair', found, flush=True)
    # Probe the jump bound on many signed forms, not only successful norms.
    checked = 0
    for w in ([1, 3], [1, 2, 2], [1, 1, 3], [1, 1, 2, 2, 2], original):
        choices = list(combinations(range(len(w)), 3))
        if len(choices) > 300:
            choices = choices[:: max(1, len(choices) // 300)]
        for indices in choices:
            for signs in product((-1, 1), repeat=2):
                terms = [
                    (1, f'x{indices[0]}'),
                    (signs[0], f'x{indices[1]}'),
                    (signs[1], f'x{indices[2]}'),
                ]
                data(w, terms)
                checked += 1
    require(found is not None, 'no-coherence test did not decide proposed implication')
    print(
        'VERIFIED weighted cut identities and jump bound on',
        checked,
        'forms',
        flush=True,
    )
