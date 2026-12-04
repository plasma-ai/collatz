"""Cyclic dual carries: literal two-fibre constructor with explicit word cost.

This does not prove noncollision: its exact zero fibre has size gcd(D,rho_0).
All construction uses the original denominator and the one complete word.
"""

from fractions import Fraction as Q
import json, math
from residual_helpers import source, EV

ROOT = EV / 'assets'

from checks import require


def prepare(w, p=3, c=1):
    K = len(w)
    D, ns, labels = source(w, p, c)
    inv = pow(p, -1, D)
    multipliers = [1 % D]
    for a in range(K):
        multipliers.append((multipliers[-1] * (1 << w[(a - 1) % K]) * inv) % D)
    require(multipliers[-1] == multipliers[0], 'dual residue monodromy')
    multipliers.pop()
    tau = sum(multipliers) % D
    require(
        (c * tau * (1 << (sum(w) - w[-1])) - ns[0]) % D == 0,
        'dual trace versus original numerator',
    )
    g = math.gcd(D, ns[0])
    require(math.gcd(D, tau) == g, 'trace zero-fibre gcd')
    j = min(range(K), key=lambda a: w[(a - 1) % K])
    half = (K + 1) // 2
    emin = min(w)
    emax = max(w)
    mass_twice = sum(1 << e for e in w) + p * K + 2 * half * ((1 << emin) + p)
    height_twice = (1 << emax) + p + 2 * half * max(1 << emin, p)
    return dict(
        w=w,
        p=p,
        c=c,
        K=K,
        D=D,
        ns=ns,
        labels=labels,
        multipliers=multipliers,
        tau=tau,
        g=g,
        j=j,
        mass_twice=mass_twice,
        height_twice=height_twice,
    )


def construct(z, r, parity=0):
    w = z['w']
    K = z['K']
    D = z['D']
    p = z['p']
    c = z['c']
    carries = []
    for v in z['multipliers']:
        a = (r * v) % D
        if 2 * a > D:
            a -= D
        carries.append(a)
    S = sum(carries)
    N = S % D
    if N % 2 != parity:
        N -= D
    require(N % 2 == parity and -D <= N < D, 'canonical parity near-band numerator')
    if parity == 0:
        require(-D < N < D, 'strict even trace range')
    require((N - S) % D == 0, 'integral trace correction')
    t = (N - S) // D
    require(abs(t) < 1 + Q(K, 2), 'trace correction height')
    carries[z['j']] += D * t
    v = []
    for a in range(K):
        term = (1 << w[(a - 1) % K]) * carries[a] - p * carries[(a + 1) % K]
        require(term % D == 0, 'local carry recurrence is not integral')
        v.append(term // D)
    require(sum(v) % 2 == parity, 'literal coefficient parity')
    require(
        sum(v[i] * z['ns'][i] for i in range(K)) == c * N,
        'literal original-numerator identity',
    )
    require((N == 0) == (parity == 0 and (r * z['tau']) % D == 0), 'zero fibre guard')
    if parity == 1:
        require((abs(N) == D) == ((r * z['tau']) % D == 0), 'odd boundary fibre guard')
    require(2 * sum(abs(a) for a in v) < z['mass_twice'], 'word mass bound')
    require(2 * max(abs(a) for a in v) < z['height_twice'], 'word height bound')
    return dict(
        r=r,
        N=c * N,
        trace=N,
        correction=t,
        carries=carries,
        v=v,
        mass=sum(abs(a) for a in v),
        height=max(abs(a) for a in v),
        support=sum(a != 0 for a in v),
    )


def run_case(name, w, p=3, c=1, all_classes=False):
    z = prepare(w, p, c)
    D = z['D']
    test = construct(z, 1 % D)
    odd_test = construct(z, 1 % D, parity=1)
    require((test['N'] == 0) == (z['g'] == D), 'r=1 detects exact ordinary collision')
    fibre = None
    if all_classes:
        require(D < 10000, 'class enumeration cap')
        seen = set()
        zero = 0
        nonzero = 0
        images = {}
        for r in range(D):
            v = construct(z, r)
            tup = tuple(v['v'])
            require(tup not in seen, 'distinct dual classes merged vectors')
            seen.add(tup)
            images[v['N']] = images.get(v['N'], 0) + 1
            if v['N'] == 0:
                zero += 1
            else:
                nonzero += 1
        require(zero == z['g'] and nonzero == D - z['g'], 'exact two-fibre count')
        require(
            len(images) == D // z['g'] and all(n == z['g'] for n in images.values()),
            'distinct image count and multiplicities',
        )
        fibre = dict(zero=zero, nonzero=nonzero)
    row = dict(
        name=name,
        K=len(w),
        A=sum(w),
        D=D,
        g=z['g'],
        tau=z['tau'],
        mass_bound=(z['mass_twice'] - 1) // 2,
        height_bound=(z['height_twice'] - 1) // 2,
        fibres=fibre,
        witness=test,
        odd_witness=odd_test,
    )
    print(
        name,
        'K',
        len(w),
        'r1 mass',
        test['mass'],
        'height',
        test['height'],
        'support',
        test['support'],
        'image',
        float(Q(test['N'], D)),
        'mass bound',
        row['mass_bound'],
        'zero',
        z['g'],
        'classes bits',
        D.bit_length(),
        flush=True,
    )
    return row


def run():
    original = json.loads((EV / 'assets/local_word.json').read_text())[0]['word']
    mountain = json.loads((ROOT / 'mountain_word.json').read_text())['word']
    rows = []
    fixtures = [
        ('original', original, 3, 1, False),
        ('mountain', mountain, 3, 1, False),
        ('shadow20', [1, 2] * 19 + [1, 6], 3, 1, False),
        ('fiveword', [1, 1, 2, 2, 2], 3, 1, True),
        ('cal122', [1, 2, 2], 3, 1, True),
        ('cal113', [1, 1, 3], 3, 1, True),
        ('minus5', [1, 2], 3, -1, True),
        ('minus17', [1, 1, 1, 2, 1, 1, 4], 3, -1, True),
        ('plus13', [1, 1, 5], 5, 1, True),
        ('plus17', [1, 3, 3], 5, 1, True),
        ('terminal', [2], 3, 1, True),
        ('terminal3', [2, 2, 2], 3, 1, True),
    ]
    expected = {
        'original': (46, 8, 27),
        'mountain': (1226, 29, 720),
        'shadow20': (40, 5, 29),
        'fiveword': (8, 4, 4),
        'cal122': (10, 5, 3),
        'cal113': (6, 4, 3),
    }
    for args in fixtures:
        row = run_case(*args)
        if args[0] in expected:
            witness = row['witness']
            require(
                tuple(witness[k] for k in ('mass', 'height', 'support'))
                == expected[args[0]],
                'retained literal witness costs',
            )
        rows.append(row)
    one = 0
    two = 0
    classes = 0
    for K in range(1, 21):
        for e in range(2, 22):
            w = [1] * (K - 1) + [e]
            if (1 << sum(w)) <= 3**K:
                continue
            z = prepare(w)
            D = z['D']
            require(z['tau'] == ((1 << e) - 2) % D, 'symbolic one-block trace')
            require(z['g'] == math.gcd(D, (1 << (e - 1)) - 1), 'one-block zero fibre')
            construct(z, 1 % D)
            one += 1
            if D < 150:
                zero = 0
                for r in range(D):
                    zero += construct(z, r)['N'] == 0
                    classes += 1
                require(zero == z['g'], 'one-block exact collision count')
    for k in range(1, 8):
        for ell in range(1, 8):
            for e in range(2, 8):
                for f in range(2, 8):
                    w = [1] * (k - 1) + [e] + [1] * (ell - 1) + [f]
                    if (1 << sum(w)) <= 3 ** len(w):
                        continue
                    z = prepare(w)
                    D = z['D']
                    numerator = 3**ell * (3**k - 2**k) + (1 << (k - 1 + e)) * (
                        3**ell - 2**ell
                    )
                    require(z['ns'][0] == numerator, 'unreduced two-block numerator')
                    require(
                        (z['tau'] * (1 << (k + ell - 2 + e)) - numerator) % D == 0,
                        'two-block trace from actual source',
                    )
                    construct(z, 1 % D)
                    two += 1
    shadow = 0
    for n in range(1, 51):
        for t in range(1, 21):
            w = [1, 2] * n
            w[-1] += t
            if (1 << sum(w)) <= 3 ** len(w):
                continue
            z = prepare(w)
            D = z['D']
            require(
                z['tau'] == (20 * ((1 << t) - 1)) % D, 'symbolic dilute-shadow trace'
            )
            require(z['g'] == math.gcd(D, 5 * ((1 << t) - 1)), 'shadow zero-fibre gcd')
            v = construct(z, 1 % D)
            if D > 20 * ((1 << t) - 1):
                require(v['N'] == 20 * ((1 << t) - 1), 'shadow exact positive residual')
                require(v['mass'] <= 11 * n - 3, 'shadow linear mass bound')
                require(v['height'] <= 3 * n + 2, 'shadow linear height bound')
            shadow += 1
    require((one, two, shadow, classes) == (287, 1363, 808, 641), 'parameter coverage')
    out = dict(
        fixtures=rows,
        one_block_cases=one,
        two_block_cases=two,
        shadow_cases=shadow,
        small_one_block_classes=classes,
    )
    print(
        'VERIFIED dual two-fibre transfer, word costs, one blocks',
        one,
        'two blocks',
        two,
        'shadows',
        shadow,
        'small one-block classes',
        classes,
        flush=True,
    )
    return out
