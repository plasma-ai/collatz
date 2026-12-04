"""Exact guards, resonant repairs, and period-multiplication first tests."""

from fractions import Fraction as F
from math import gcd
from .core import affine, compose, fixed, prods, rational_cycle
from .checks import require


def mod_fraction(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def ab3():
    A, B = ((1, 2), (1, 2, 3))
    H = (F(37, 26), F(3, 26))
    require(
        compose(H, affine((2, 1))) == compose(affine(A), H),
        'compose(H, affine((2, 1))) == compose(affine(A), H)',
    )
    require(
        compose(H, affine((2, 2, 2))) == compose(affine(B), H),
        'compose(H, affine((2, 2, 2))) == compose(affine(B), H)',
    )
    for word in (A, B):
        terms = prods(word)
        require((F(9, 2), F(5, 2)) in terms, '(F(9, 2), F(5, 2)) in terms')
        require(
            all(
                (
                    a <= F(9, 2) and (F(9, 2) - a) * 11 + F(5, 2) - b >= 0
                    for a, b in terms
                )
            ),
            'all((a <= F(9, 2) and (F(9, 2) - a) * 11 + F(5, 2) - b >= 0 for a, b in terms))',
        )
    for word in ((2, 1), (2, 2, 2)):
        terms = prods(word, H)
        ceiling = (F(111, 26), F(35, 26))
        require(ceiling in terms, 'ceiling in terms')
        require(
            all(
                (
                    a <= ceiling[0] and (ceiling[0] - a) * 11 + ceiling[1] - b >= 0
                    for a, b in terms
                )
            ),
            'all((a <= ceiling[0] and (ceiling[0] - a) * 11 + ceiling[1] - b >= 0 for a, b in terms))',
        )
    require(
        compose(H, affine((2, 1), 5)) != compose(affine(A, 5), H),
        'compose(H, affine((2, 1), 5)) != compose(affine(A, 5), H)',
    )
    source = A * 6 + B
    x = fixed(source)
    y = H[0] * x + H[1]
    require(
        x.denominator % 13 and y.denominator % 13 == 0,
        'x.denominator % 13 and y.denominator % 13 == 0',
    )
    n, E = (len(source), sum(source))
    D = 2**E - 3**n
    print(
        'AB3 closed 13-integral countermodel to residue forcing:',
        'type',
        (n, E),
        'D',
        D,
        'x',
        x,
        'x mod13',
        mod_fraction(x, 13),
        'H(x)',
        y,
    )
    print(
        'resonance count order of 6 mod13:',
        next((j for j in range(1, 13) if pow(6, j, 13) == 1)),
    )


def rounded_repair():
    edges = {j: [] for j in range(14)}
    for j in edges:
        for d in (0, 1):
            q = 9 * j - 13 * d
            if q % 8 == 0 and 0 <= q // 8 <= 13:
                edges[j].append((d, q // 8))
    survivors = set(edges)
    while True:
        new = {j for j in survivors if any((k in survivors for _, k in edges[j]))}
        if new == survivors:
            break
        survivors = new
    require(survivors == {0, 13}, 'survivors == {0, 13}')
    require(
        {j for j in edges if any((edges[k] for _, k in edges[j]))} == {0, 13},
        '{j for j in edges if any((edges[k] for _, k in edges[j]))} == {0, 13}',
    )
    print('rounded neutral-A graph:', edges, 'recurrent states', sorted(survivors))


def bounded_cycles(c, limit):
    successor = {}
    exponents = {}
    for z in range(1, limit + 1, 2):
        p = 3 * z + c
        a = (p & -p).bit_length() - 1
        nxt = p >> a
        successor[z] = nxt
        exponents[z] = a
    done = set()
    cycles = []
    for start in successor:
        z = start
        path = []
        seen = {}
        while z in successor and z not in done and (z not in seen):
            seen[z] = len(path)
            path.append(z)
            z = successor[z]
        if z in seen:
            cycle = path[seen[z] :]
            cycles.append((cycle, [exponents[v] for v in cycle]))
        done.update(path)
    return cycles


def period_lifting():
    roots = [
        '121213',
        '1113213',
        '1221223',
        '11231124',
        '11312133',
        '112132142',
        '112212134',
        '1112233113',
        '12222221223',
    ]
    for digits in roots:
        s = tuple(map(int, digits))
        xs, M = rational_cycle(s)
        delta = xs[0].denominator
        maxz = int(max(xs) * delta)
        cs = bounded_cycles(delta, maxz - 2)
        same = [(c, w) for c, w in cs if sum(w) * len(s) == len(w) * sum(s)]
        require(not same, 'no smaller cycle of the source ratio: ' + digits)
        nonterm = [(c, w) for c, w in cs if c != [delta]]
        print(
            'period-lift',
            digits,
            'denominator',
            delta,
            'source max scaled',
            maxz,
            'smaller cycles',
            len(cs),
            'same ratio',
            len(same),
            'nonterminal smaller',
            len(nonterm),
            'types',
            [(len(w), sum(w), max(c)) for c, w in nonterm],
        )


def quadratic_one_state():
    from .core import comps

    for a in (1, 2):
        c = fixed((a,))
        print(
            'quadratic source',
            a,
            'forced critical point',
            c,
            'target fixed points',
            [(t, str(fixed(t))) for t in comps(2 * a, 2)],
        )
    require(
        fixed((1,)) == F(-1) and fixed((2,)) == F(1),
        'fixed((1,)) == F(-1) and fixed((2,)) == F(1)',
    )


def grouped_families():
    A, B = ((1, 2), (1, 2, 3))

    def certify(H, source, target):
        require(
            compose(H, affine(target)) == compose(affine(source), H),
            'compose(H, affine(target)) == compose(affine(source), H)',
        )
        require(
            compose(H, affine((2, 2, 2))) == compose(affine(B), H),
            'compose(H, affine((2, 2, 2))) == compose(affine(B), H)',
        )
        aa, bb = affine(source)
        terms = prods(target, compose((1 / aa, -bb / aa), H)) + prods((2, 2, 2), H)
        require(
            all(
                (
                    a <= F(9, 2) and (F(9, 2) - a) * 43 + F(5, 2) - b > 0
                    for a, b in terms
                )
            ),
            'all((a <= F(9, 2) and (F(9, 2) - a) * 43 + F(5, 2) - b > 0 for a, b in terms))',
        )

    single_count = 0
    for h in range(2, 31):
        d = 9**h - 8**h
        for i in range(h):
            s = 9 ** (h - 1 - i) * 8**i
            lam = F(37 * (3 * d + s), 104 * d)
            H = (lam, 1 - F(23, 37) * lam)
            if lam <= (F(9, 8) if i < h - 1 else F(81, 64)):
                target = A * i + (2, 1) + A * (h - i - 1)
                certify(H, A * h, target)
                aa, bb = affine(A * h)
                terms = prods(target, compose((1 / aa, -bb / aa), H)) + prods(
                    (2, 2, 2), H
                )
                ceiling = (
                    (4 * H[0], 4 * H[1])
                    if i < h - 1
                    else (32 * H[0] / 9, (32 * H[1] - 28) / 9)
                )
                require(ceiling in terms, 'ceiling in terms')
                require(
                    all(
                        (
                            a <= ceiling[0]
                            and (ceiling[0] - a) * 43 + ceiling[1] - b >= 0
                            for a, b in terms
                        )
                    ),
                    'all((a <= ceiling[0] and (ceiling[0] - a) * 43 + ceiling[1] - b >= 0 for a, b in terms))',
                )
                single_count += 1
    paired_count = 0
    for r in range(2, 31):
        p, q = (9**r, 8**r)
        lam = F(37 * (7 * p + 9 * q), 312 * (p + q))
        H = (lam, 1 - F(23, 37) * lam)
        target = (1,) + A * (r - 1) + (1, 2, 2) + A * (r - 1)
        certify(H, A * (2 * r), target)
        aa, bb = affine(A * (2 * r))
        terms = prods(target, compose((1 / aa, -bb / aa), H)) + prods((2, 2, 2), H)
        ac = F(p, q)
        ceilings = [(6 * H[0] / ac, 6 * (H[1] + 5) / ac - 28), (4 * H[0], 4 * H[1])]
        require(
            all((c in terms for c in ceilings)), 'all((c in terms for c in ceilings))'
        )
        require(
            all(
                (
                    any(
                        (a <= ca and (ca - a) * 43 + cb - b >= 0 for ca, cb in ceilings)
                    )
                    for a, b in terms
                )
            ),
            'all((any((a <= ca and (ca - a) * 43 + cb - b >= 0 for ca, cb in ceilings)) for a, b in terms))',
        )
        if r % 12 == 3:
            require(
                H[0].denominator % 13 and H[1].denominator % 13,
                'H[0].denominator % 13 and H[1].denominator % 13',
            )
        paired_count += 1
    require((single_count, paired_count) == (447, 29), 'parameter check ranges')
    print(
        'grouped exact identity/production calibrations:',
        single_count,
        'single swaps,',
        paired_count,
        'paired blocks',
    )
    for r, q in ((6, 1), (60, 12), (60, 10)):
        D = 2 ** (3 * r + 6 * q) - 3 ** (2 * r + 3 * q)
        require(D > 0, 'D > 0')
        print(
            'resonance repair fixture',
            r,
            q,
            'D gates',
            [gcd(D, k) for k in (13, 217, 9**10 - 8**10, 1241)],
        )
    require(gcd(2**240 - 3**150, 1241) == 1, 'gcd(2 ** 240 - 3 ** 150, 1241) == 1')
    for H, src, tgt in [
        ((F(2035, 1736), F(471, 1736)), A * 3, (1, 2, 1, 2, 2, 1)),
        ((F(9213, 9928), F(4201, 9928)), A * 6, (1, 1, 2, 1, 2, 1, 2, 2, 1, 2, 1, 2)),
    ]:
        require(
            compose(H, affine(tgt, 5)) != compose(affine(src, 5), H),
            'compose(H, affine(tgt, 5)) != compose(affine(src, 5), H)',
        )


def interrupted_three_group():
    A, B = ((1, 2), (1, 2, 3))
    lam = F(2035, 1736)
    hs = [(lam, 5 * lam - 5 - F(v, 217)) for v in (128, 144, 162)]
    targets = (A, A, (2, 1))
    for j, H in enumerate(hs):
        require(
            compose(H, affine(targets[j])) == compose(affine(A), hs[(j + 1) % 3]),
            'compose(H, affine(targets[j])) == compose(affine(A), hs[(j + 1) % 3])',
        )
    require(
        [H[0] * fixed(B) + H[1] for H in hs] == [F(1), F(201, 217), F(183, 217)],
        '[H[0] * fixed(B) + H[1] for H in hs] == [F(1), F(201, 217), F(183, 217)]',
    )
    for z0, pre in ((201, 29), (183, 7)):
        z = z0
        seen = {}
        zs = []
        es = []
        while z not in seen:
            require(len(zs) < 10000, 'len(zs) < 10000')
            seen[z] = len(zs)
            zs.append(z)
            p = 3 * z + 217
            a = (p & -p).bit_length() - 1
            es.append(a)
            z = p >> a
        k = seen[z]
        require(
            k == pre and len(zs) - k == 24 and (sum(es[k:]) == 51),
            'k == pre and len(zs) - k == 24 and (sum(es[k:]) == 51)',
        )
        print('interrupted h3 anchor', z0, 'preperiod', pre, 'cycle type', (24, 51))


def paired_phase_anchors():
    A, B = ((1, 2), (1, 2, 3))
    H = (F(9213, 9928), F(4201, 9928))
    target = (1, 1, 2, 1, 2, 1, 2, 2, 1, 2, 1, 2)
    expected = [
        (F(1), 0, 1, 2),
        (F(2725, 1241), 17, 40, 84),
        (F(149, 73), 1, 32, 60),
        (F(2317, 1241), 11, 40, 84),
        (F(61, 73), 2, 32, 60),
        (F(1133, 1241), 13, 40, 84),
    ]
    for j, (anchor, pre, n, E) in enumerate(expected):
        a, b = affine(A * j)
        hj = compose(compose((1 / a, -b / a), H), affine(target[: 2 * j]))
        z = hj[0] * fixed(B) + hj[1]
        require(z == anchor, 'z == anchor')
        seen = {}
        zs = []
        es = []
        while z not in seen:
            require(
                len(zs) < 10000 and z.denominator % 2 and z.numerator % 2,
                'len(zs) < 10000 and z.denominator % 2 and z.numerator % 2',
            )
            seen[z] = len(zs)
            zs.append(z)
            v = 3 * z + 1
            require(v, 'v')
            a = (v.numerator & -v.numerator).bit_length() - 1
            require(a > 0, 'a > 0')
            es.append(a)
            z = v / 2**a
        k = seen[z]
        require(
            (k, len(zs) - k, sum(es[k:])) == (pre, n, E),
            '(k, len(zs) - k, sum(es[k:])) == (pre, n, E)',
        )
        cyc = tuple(es[k:])
        require(fixed(cyc) == z, 'fixed(cyc) == z')
        if (n, E) == (40, 84):
            require(
                affine(cyc * 3)[0] / affine(B * 40)[0] == F(1, 2**12),
                'affine(cyc * 3)[0] / affine(B * 40)[0] == F(1, 2 ** 12)',
            )
        if (n, E) == (32, 60):
            require(
                affine(cyc * 3)[0] / affine(B * 32)[0] == 2**12,
                'affine(cyc * 3)[0] / affine(B * 32)[0] == 2 ** 12',
            )
        print(
            'paired phase', j, 'anchor', anchor, 'preperiod', pre, 'cycle type', (n, E)
        )
    require(
        (3 * (40 + 32), 3 * (84 + 60)) == (3 * 72, 6 * 72),
        '(3 * (40 + 32), 3 * (84 + 60)) == (3 * 72, 6 * 72)',
    )


def run():
    ab3()
    rounded_repair()
    quadratic_one_state()
    period_lifting()
    grouped_families()
    interrupted_three_group()
    paired_phase_anchors()
