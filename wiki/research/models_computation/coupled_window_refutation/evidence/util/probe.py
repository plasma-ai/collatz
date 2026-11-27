"""Exact local-window arithmetic for the literal integer G3 supplier."""

from guard import require
from fractions import Fraction


def valuation(n):
    require(n != 0, 'n != 0')
    n = abs(n)
    return (n & -n).bit_length() - 1


def advance(n, multiplier=3, offset=1):
    z = multiplier * n + offset
    if isinstance(z, Fraction):
        a = valuation(z.numerator) - valuation(z.denominator)
        return (z / (1 << a), a)
    a = valuation(z)
    return (z >> a, a)


def horizon(n):
    if isinstance(n, Fraction):
        p, q = (n.numerator**8, n.denominator**8)
        h = p.bit_length() - q.bit_length()
        if p < q << h:
            h -= 1
        require(q << h <= p < q << h + 1, 'q << h <= p < q << h + 1')
        return h
    return (n**8).bit_length() - 1


def window(n, budget=None):
    h = horizon(n) if budget is None else budget
    ns, av, ws = ([n], [0], [0])
    while True:
        q, a = advance(ns[-1])
        require(a >= 1, 'a >= 1')
        if av[-1] + a > h:
            break
        ns.append(q)
        av.append(av[-1] + a)
        ws.append(ws[-1] + 19 - 10 * a)
    lam = max(ws)
    args = [i for i, v in enumerate(ws) if v == lam]
    return dict(H=h, J=len(ns) - 1, lam=lam, args=args, ns=ns, A=av, w=ws, next_a=a)


def inspect(n):
    s, a = advance(n)
    old = window(n)
    shifted = window(n, a + horizon(s))
    mu1 = max(shifted['w'][1:]) if shifted['J'] else 19 - 10 * a
    x = max(0, mu1 - old['lam'])
    T = shifted['J']
    y = shifted['ns'][-1]
    end = window(y)
    u = end['args'][0]
    gain = shifted['w'][-1] + end['lam'] - old['lam']
    return dict(
        m=n,
        x=x,
        H=old['H'],
        H1=horizon(s),
        J=old['J'],
        T=T,
        A=shifted['A'][-1],
        y=y,
        Hy=end['H'],
        min_n=min(shifted['ns']),
        lambda0=old['lam'],
        lambday=end['lam'],
        gain=gain,
        excess=gain - 3 * T,
        u=u,
        u_last=end['args'][-1],
        B=end['A'][u],
        Jy=end['J'],
        a_next=shifted['next_a'],
    )


def controls():
    specifications = [
        (3, -1, [5, 7]),
        (3, -1, [17, 25, 37, 55, 41, 61, 91]),
        (5, 1, [13, 33, 83]),
        (5, 1, [17, 43, 27]),
    ]
    rows = []
    for mult, offset, ns in specifications:
        vals = []
        for i, n in enumerate(ns):
            y, a = advance(n, mult, offset)
            require(y == ns[(i + 1) % len(ns)], 'y == ns[(i + 1) % len(ns)]')
            vals.append(a)
        require(1 not in ns, '1 not in ns')
        rows.append(
            dict(
                multiplier=mult,
                offset=offset,
                cycle=ns,
                valuations=vals,
                finite_core_converges=False,
            )
        )
    return rows


def first_test():
    require(100**5 < 33**5 * 2**8, 'core growth margin')
    require(50**8 < 33**8 * 2**5, 'shifted horizon grows at most five')
    q = Fraction(3**41 - 2**41, 2**65 - 3**41)
    ns, vals, p = ([], [], q)
    for _ in range(41):
        ns.append(p)
        p, a = advance(p)
        vals.append(a)
    require(
        p == q and vals == [1] * 40 + [25] and (min(ns) > 33),
        'p == q and vals == [1] * 40 + [25] and (min(ns) > 33)',
    )
    ranks = [p**10 * 2 ** window(p)['lam'] for p in ns]
    require(ranks.index(min(ranks)) == 7, 'ranks.index(min(ranks)) == 7')
    r = ns[7]
    row = inspect(r)
    require(
        (
            row['T'],
            row['A'],
            row['lambda0'],
            row['lambday'],
            row['x'],
            row['gain'],
            row['u'],
            row['B'],
        )
        == (66, 90, 300, 441, 54, 495, 129, 201),
        "(row['T'], row['A'], row['lambda0'], row['lambday'], row['x'], row['gain'], row['u'], row['B']) == (66, 90, 300, 441, 54, 495, 129, 201)",
    )
    w = window(r, 1 + horizon(advance(r)[0]))
    bits = 1 + max((A + horizon(n) for A, n in zip(w['A'], w['ns'])))
    require(bits == 292, 'bits == 292')
    modulus = 1 << bits
    lift = r.numerator * pow(r.denominator, -1, modulus) % modulus
    require(
        lift
        == 3493610130408463252103052301871831872498362490744911312500957720029813489255487608193023,
        'lift == 3493610130408463252103052301871831872498362490744911312500957720029813489255487608193023',
    )
    lr = inspect(lift)
    require((lr['H'], lr['x']) == (2326, 0), "(lr['H'], lr['x']) == (2326, 0)")
    lp, rp, A = (lift, r, 0)
    steps = 0
    while True:
        rn, ra = advance(rp)
        if A + ra >= bits:
            break
        ln, la = advance(lp)
        require(la == ra, 'la == ra')
        A += ra
        steps += 1
        lp, rp = (ln, rn)
    return dict(
        rational_min=q,
        rational_phase=r,
        rational=row,
        lift_bits=bits,
        prescribed_steps=steps,
        prescribed_A=A,
        lift=lr,
        controls=controls(),
        coarse=inspect(52832768957887423),
    )
