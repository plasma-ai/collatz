from checks import require

"""Counterexample-first reconstruction of R1, with exact interval arithmetic.

Inputs are source words and weights only; no cached verdict is consumed.
Run single-threaded under the campaign memory wrapper.
"""
from fractions import Fraction as F
from math import ceil, floor, gcd, lcm


def affine(w, p=3, offset=1):
    a = b = 0
    for e in w:
        b = p * b + offset * 2**a
        a += e
    return (2**a, p ** len(w), b, 2**a - p ** len(w))


def source(w, p=3, offset=1):
    _, _, b, D = affine(w, p, offset)
    rho = [b]
    for e in w:
        num = p * rho[-1] + offset * D
        require(num % 2**e == 0, 'num % 2 ** e == 0')
        rho.append(num // 2**e)
    require(rho.pop() == b, 'rho.pop() == b')
    return (D, rho)


def chart(w, p=3, offset=1):
    T, Q, B, D = affine(w, p, offset)
    eps = 1 if D < 0 else -1
    return (F(abs(D), T), F(eps * B, T), eps, T, B)


def v2(z):
    z = F(z)
    require(z, 'z')

    def iv(n):
        n = abs(n)
        return (n & -n).bit_length() - 1

    return iv(z.numerator) - iv(z.denominator)


def clog2(z):
    z = F(z)
    require(z > 0, 'z > 0')
    k = z.numerator.bit_length() - z.denominator.bit_length()
    return k if F(2) ** k >= z else k + 1


def build(w, P, j, hs, p=3, offset=1):
    cuts = (0, len(P), j)
    arcs = (w[: len(P)], w[len(P) : j], w[j:])
    prefixes = (P, P, (w[j],))
    charts = [chart(a, p, offset) for a in prefixes]
    D, rho = source(w, p, offset)
    cs = [a * F(rho[cuts[s]], D) + b for s, (a, b, *_) in enumerate(charts)]
    edges = []
    for s, W in enumerate(arcs):
        sn = (s + 1) % 3
        T, Q, B, _ = affine(W, p, offset)
        a, b, *_ = charts[s]
        an, bn, *_ = charts[sn]
        ell = F(Q, T) * an / a
        beta = an * F(B, T) + bn - ell * b
        require(cs[sn] == ell * cs[s] + beta, 'cs[sn] == ell * cs[s] + beta')
        mu = ell * F(hs[sn], hs[s])
        require(0 < mu < 1, '0 < mu < 1')
        den = lcm(ell.denominator, beta.denominator)
        N, M, L = (den, int(ell * den), int(beta * den))
        g = gcd(N, M)
        require(L % (2 * g) == 0, 'L % (2 * g) == 0')
        N, M, L = (N // g, M // g, L // g)
        t0 = -L // 2 * pow(M, -1, N) % N
        t1 = (M * t0 + L // 2) // N
        require(N * t1 - M * t0 == L // 2, 'N * t1 - M * t0 == L // 2')
        dbase = 2 * (hs[sn] * t1 - hs[s] * t0)
        step = 2 * (N * hs[s] - M * hs[sn])
        actual = hs[sn] * cs[sn] - hs[s] * cs[s]
        edges.append(
            dict(
                s=s,
                sn=sn,
                ell=ell,
                beta=beta,
                mu=mu,
                p=hs[sn] * beta / (1 - mu),
                alpha=(1 + mu) / (1 - mu),
                N=N,
                M=M,
                t0=t0,
                t1=t1,
                dbase=dbase,
                step=step,
                actual=actual,
            )
        )
    return (cuts, arcs, prefixes, charts, D, rho, cs, edges)


def analyze(w, P, j, hs, center=0):
    cuts, arcs, prefixes, charts, D, rho, cs, edges = build(w, P, j, hs)
    require(D > 0 and rho[0] % D, 'D > 0 and rho[0] % D')
    out = []
    allY = [1]
    allk = []
    for ed in edges:
        s, sn = (ed['s'], ed['sn'])
        bound = 2 * (ed['p'] - center) / ed['alpha']
        lo, hi = (min(0, bound), max(0, bound))
        ka = ceil((lo - ed['dbase']) / ed['step'])
        kb = floor((hi - ed['dbase']) / ed['step'])
        count = max(0, kb - ka + 1)
        require(count < 200000, ('candidate box too large', len(w), s, count))
        u = s if s in (0, 1) else sn
        _, _, _, Tu, Bu = charts[u]
        eps = charts[u][2]
        kappa = v2(hs[s] - ed['ell'] * hs[sn]) - sum(P)
        if u == sn:
            kappa -= v2(ed['ell'])
        allk.append(kappa)
        bad = []
        for k in range(ka, kb + 1):
            d = ed['dbase'] + ed['step'] * k
            if d == 0:
                continue
            c0 = 2 * (ed['t0'] - ed['N'] * k)
            c1 = 2 * (ed['t1'] - ed['M'] * k)
            require(
                c1 == ed['ell'] * c0 + ed['beta'], "c1 == ed['ell'] * c0 + ed['beta']"
            )
            require(d == hs[sn] * c1 - hs[s] * c0, 'd == hs[sn] * c1 - hs[s] * c0')
            X = Tu * (c0 if u == s else c1) - eps * Bu
            allY.append(abs(X))
            vd = v2(d - ed['actual'])
            vx = v2(D * X - rho[cuts[u]])
            require(vd == kappa + vx, 'vd == kappa + vx')
            bad.append((d, X, vd))
        need = max([1] + [vd + 1 for _, _, vd in bad])
        first = None
        for look in range(1, 2 * len(w) + 10):
            lw = sum((arcs[(s + i) % 3] for i in range(1, look + 1)), ())
            if len(lw) < len(prefixes[sn]):
                continue
            full = arcs[s] + lw
            depth = min(
                sum(full) + 1 - sum(prefixes[s]), sum(lw) + 1 - sum(prefixes[sn])
            )
            residues = []
            for word, which in ((full, s), (lw, sn)):
                T, Q, B, DD = affine(word)
                mod = 2 ** (sum(word) + 1)
                x = B * pow(DD, -1, mod) % mod
                a, b, *_ = charts[which]
                c = a * x + b
                require(
                    c.denominator == 1 and c % 2 == 0,
                    'c.denominator == 1 and c % 2 == 0',
                )
                residues.append(int(c))
            mod = 2**depth
            cl = (hs[sn] * residues[1] - hs[s] * residues[0]) % mod
            require(
                (ed['actual'].numerator * pow(ed['actual'].denominator, -1, mod) - cl)
                % mod
                == 0,
                "(ed['actual'].numerator * pow(ed['actual'].denominator, -1, mod) - cl) % mod == 0",
            )
            safe = all(((d - cl) % mod for d, _, _ in bad))
            require(safe == (depth >= need), 'safe == (depth >= need)')
            if safe:
                first = (look, depth)
                break
        require(first is not None, 'first is not None')
        out.append(
            dict(
                edge=s,
                bad_pairs=len(bad),
                kappa=kappa,
                depth_needed=need,
                first_lookahead=first,
                candidates=bad if len(w) == 3 else [],
            )
        )
    Y = max(allY)
    beta_star = max(1, sum(w) + clog2(Y + max((F(r, D) for r in rho))) + max(allk) + 1)
    require(
        beta_star >= max((ed['depth_needed'] for ed in out)),
        "beta_star >= max((ed['depth_needed'] for ed in out))",
    )
    return dict(
        word=w,
        type=(len(w), sum(w)),
        prefix=P,
        cut=j,
        weights=hs,
        center=str(center),
        Y=str(Y),
        beta_star=beta_star,
        edges=out,
    )
