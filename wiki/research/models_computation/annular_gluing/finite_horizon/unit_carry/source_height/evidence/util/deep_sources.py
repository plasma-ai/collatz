"""Recompute the retained deep-source witnesses using integer comparisons only.

Discovery searches are not needed. All numerical claims below concern these
explicit finite inputs. No general P16 or Collatz conclusion is asserted.
"""

from util.source_cells import analyse, H, step


def require(p, message):
    if not p:
        raise AssertionError(message)


def test_rank(m, n, A, t, E, W=19):
    b = n << A
    e = E - W * t
    lhs, rhs = b**10, m**10
    if e >= 0:
        lhs <<= e
    else:
        rhs <<= -e
    return lhs < rhs


def first_envelope(d):
    ns = list(map(int, d['ns']))
    A, w = d['As'], d['ws']
    k0, T, j0 = d['H0'], d['T'], d['J0']
    # All named sources are tested from the final in-horizon prefix.
    # Monotonicity of the proved envelope then rules out every earlier prefix.
    for ell in range(j0, len(A)):
        M0 = max(w[s] for s in range(ell + 1) if A[s] <= k0)
        for t in range(1, min(ell, T) + 1):
            Kt = A[t] + H(ns[t], 16)
            Mt = max(w[s] for s in range(t, ell + 1) if A[s] <= Kt)
            Ft = max(Mt, w[ell] + 9 * (Kt - A[ell])) if A[ell] <= Kt else Mt
            E = min(9 * max(0, Kt - k0), Ft - M0)
            if test_rank(ns[0], ns[t], A[t], t, E):
                return dict(
                    ell=ell,
                    A=A[ell],
                    t=t,
                    extra=A[ell] - k0,
                    deep=ell > j0 and min(ns[: j0 + 1]) >= 3,
                )
    return None


def backwards(d, mult=3, add=1):
    ns = list(map(int, d['ns']))
    A = d['As']
    tested = 0
    for s in sorted(set(d['argmax'] + [d['J0'] + 1])):
        if s == 0:
            continue
        mod, j = mult, 1
        while mod <= ns[s]:
            mod *= mult
            j += 1
        if j > s:
            continue
        B = [A[s] - A[s - r] for r in range(1, j + 1)]
        r = (add * sum(mult**i * pow(2, -b, mod) for i, b in enumerate(B))) % mod
        require(r == ns[s], ('backwards residue', ns[0], s, j, r, ns[s]))
        tested += 1
    return tested


def coarse(m, c=32, W=30, mult=3, add=1):
    n, A, t = m, 0, 0
    H0 = H(m, c)
    while True:
        n, a = step(n, mult, add)
        A += a
        t += 1
        if t == 1:
            K1 = A + H(n, c)
        if A > K1:
            return None
        E = (W - 10) * max(0, A + H(n, c) - H0)
        if test_rank(m, n, A, t, E, W):
            if (mult, add) == (3, 1):
                require((n**248 << 3 * t) < m**248, ('Q32 decrease', m, t))
            return dict(t=t, A=A, n=n)


def terminal_padding(y):
    n, d, D = y, 0, 0
    while n != 1:
        n, a = step(n)
        d += 1
        D += a
        require(d < 20000, ('test input convergence cap', y))
    r = 6 * d + 1
    t = d + r
    A = D + 2 * r
    K = A + 1
    require(18 + 501 * t < 270 * A, ('linear exponent guard', y, d, D))
    rows = []
    for z in (1, 3, 17):
        m = y + (z << K)
        n = m
        At = 0
        for i in range(t):
            n, a = step(n)
            At += a
            if i == 0:
                a0, n1 = a, n
        expected = 1 + 3**t * (z << (K - D - 2 * r))
        require(n == expected and At == A, ('terminal padding formula', y, z))
        require(A - a0 <= H(n1, 16), ('allowed time', y, z))
        b = n << A
        require(b**10 < (m**10 << 19 * t), ('first guard', y, z))
        require((b**154 << 9) < (m**154 << (19 * t + 135 * A)), ('second guard', y, z))
        rows.append(dict(z=z, t=t, A=A, K=K))
    return dict(y=y, d=d, D=D, r=r, tests=rows)


def run_checks():
    # expected: first actual drop, minimal observed A past H0, first certificate time
    expected = {
        51173735510107: (6, 10, 13),
        3542887: (1, 3, 1),
        30957503: (14, 7, 225),
        21146727: (3, 13, 3),
        1224961663: (27, 89, 293),
        1837442495: (17, 76, 292),
        3743559068799: (1, 2, 1),
        100759293214567: (58, 81, 65),
        104899295810901231: (1, 10, 1),
        268360655214719480367: (4, 20, 5),
        6852539645233079741799: (135, 143, 138),
        7219136416377236271195: (140, 150, 143),
    }
    out = dict(witnesses=[], controls=[])
    for m, wanted in expected.items():
        d = analyse(m, detail=True)
        cert = first_envelope(d)
        require(cert is not None and cert['deep'], ('deep source', m, cert))
        got = (d['first_rank_drop'], cert['extra'], cert['t'])
        require(got == wanted, ('exact witness profile', m, got, wanted))
        ns = list(map(int, d['ns']))
        j = d['J0']
        e = j + 1
        row = dict(
            m=m,
            K0=d['H0'],
            j0=j,
            T=d['T'],
            first_drop=got[0],
            first_certificate=cert,
            n_exit=ns[e],
            A_exit=d['As'][e],
            backwards_tests=backwards(d),
            Q32=coarse(m),
        )
        require(row['Q32'] is not None, ('Q32 hard-instance coverage', m))
        firstdip = next((t for t in range(1, d['T'] + 1) if ns[t] < m), None)
        row['first_ordinary_dip'] = firstdip
        if m in (21146727, 30957503, 1224961663):
            require(d['As'][e] - d['As'][j] == 1, ('exit-letter counterexample', m))
        if m == 51173735510107:
            require(
                (d['H0'], j, d['T'], d['As'][e], ns[e])
                == (728, 459, 464, 729, 54194779318049),
                'exact conditional exit-height counterexample',
            )
            require(ns[e] > m and got[0] == 6, 'nonimmediate larger exit')
            support = d['argmax'][1]
            require(
                support == 463 and ns[support] == 45726845049605,
                'first new supporting state',
            )
            rank_bits = [
                (ns[v] ** 10).bit_length() + d['mus'][v] - d['ws'][v]
                for v in (0, e, support)
            ]
            require(rank_bits == [1897, 595, 585], 'source, exit and support ranks')
        if m == 104899295810901231:
            require(
                ns[e] == 953027540997950603 and ns[e] > m,
                'larger exit despite immediate rank drop',
            )
        if m == 3743559068799:
            require(ns[e] == 5075494268753 and ns[e] > m, 'exit-height counterexample')
        if m == 1224961663:
            gains = [d['mus'][t] - d['mus'][0] for t in range(1, 28)]
            require(gains == [29, 62] + [79] * 6 + [82] * 19, 'four supporting phases')
            require(d['As'][d['argmax'][9]] == 557, 'late support valuation')
            for t, wanted in (
                (1, (302, 492, 118097)),
                (2, (309, 502, 252233)),
                (3, (312, 506, 425645)),
                (9, (339, 557, 1457)),
            ):
                support = d['argmax'][t]
                require(
                    (support, d['As'][support], ns[support]) == wanted,
                    'exact support table',
                )
        if m == 30957503:
            require(
                all(d['argmax'][t] == 249 for t in range(1, 14)),
                'one record supports thirteen nondescents',
            )
        if m in (6852539645233079741799, 7219136416377236271195):
            require(
                firstdip
                == {6852539645233079741799: 133, 7219136416377236271195: 138}[m],
                ('ordinary and rank dips differ', m),
            )
        out['witnesses'].append(row)
        print('PASS literal', m, 'first', got[0], 'extra', got[1], flush=True)
    for mult, add, m in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)):
        d = analyse(m, mult=mult, add=add, detail=True)
        require(d['first_rank_drop'] is None, ('native minimum rank', mult, add, m))
        least = 17 if (mult, add, m) == (5, 1, 27) else m
        require(
            coarse(least, mult=mult, add=add) is None,
            ('native Q32 failure', mult, add, m),
        )
        out['controls'].append(
            dict(mult=mult, add=add, m=m, backwards_tests=backwards(d, mult, add))
        )
    require(step(1, 3, -1) == (1, 1), 'minus-three anchor has valuation one')
    require(step(1, 5, 1) == (3, 1), 'five-plus-one anchor is not fixed')
    print('PASS: exact witnesses, native controls and backwards residues')

    return out
